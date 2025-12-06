import socket
import threading
from threading import *
import time
import pickle
import numpy as np
from services.resource.utilize.Reource_zone.UE_Zone_Creatore import Fog_broker
from services.resource.utilize.send_message import send_message
from services.resource.utilize.Scheduling.discreate_scheduling import run as RUN
from services.resource.utilize.Reource_zone.clouds_resource import Cloud
from services.resource.utilize.Calcuation_model.Caculation.calculation import Calculation
from common.connection import Server
current_times=[]
flags=[]
inter_time=[]
number_zone=0
zones=[]
clouds=[]
Fog_b=0
scheduled_list=[]
task_list=[]
ue_zone=[]
job_list=[]
add_ue=[]
obj=0
flag_srver=1











# this program is resource Server that reiceve request from client, and detect requset and pass request to a function



# this function for once call when broker request from server fo initial
def connection(Data):
    global current_times,flags,inter_time,number_zone,Fog_b,zones,scheduled_list,task_list,clouds,job_list,add_ue,obj
    number_zone=Data["numbers_zone"]

    for i in range(number_zone):
        job_list.append([])
        task_list.append([])
        scheduled_list.append([])
        add_ue.append(-1)
        current_times.append(0)
    flags=Data["flags"]
    inter_time=Data["inter_time"]
    # create fog zone and cloud based on number of Ue zone
    Fog_b=Fog_broker(number_zone)
    Clouds=Cloud()
    clouds=Clouds.create_clouds_device()
    zones=Fog_b.createfog()
    obj=threading.Lock()
    response=zones#f"fog-zones is intialized.\n there are {number_zone} zone in environment"
    return  response


# For the first time that Ue environment send request for execut task, call this function
def scheduling(Data):
    global current_times,flags,inter_time,number_zone,Fog_b,zones,scheduled_list,task_list,ue_zone,clouds,job_list,task_list,add_ue,obj
    index=0
    ue_zone=Data["data"]
    threads=[]
    for i in range(number_zone):
        for j in range(number_zone):
            if ue_zone[j][0]["assign_resource"]==i:
                index=j
                break
        select_ue_zone=Data["data"][index]
        threads.append(threading.Thread(target=RUN,args=(i,zones,select_ue_zone,clouds,scheduled_list,job_list,task_list,current_times,inter_time,flags,add_ue,obj)))
        threads[i].start()
    for i in range(number_zone):
        threads[i].join()
    if flags[0]==0:
        response={"data":0,"flags":1}
        return response
    response={"data":ue_zone,"flags":0}
    return response

# when a new edge joined to ue environment for execut task, call this function
def scheduling_add_ue(Data):
    global current_times,flags,inter_time,number_zone,Fog_b,zones,scheduled_list,task_list,ue_zone,clouds,job_list,task_list,add_ue,obj
    zone_id=Data["zone_id"]
    index=0
    threads=[]
    new_device=[]
    for k in range(len(flags)): flags[k]=1
    for i in range(number_zone):
        for j in range(number_zone):
            if ue_zone[j][0]["assign_resource"]==i:
                index=j

        if zone_id==i:
            add_ue[i]=1
            new_device=Data["data"]
        else:
            add_ue[i]=0
            new_device=[]
        select_ue_zone=ue_zone[index]
        threads.append(threading.Thread(target=RUN,args=(i,zones,select_ue_zone,clouds,scheduled_list,job_list,task_list,current_times,inter_time,flags,add_ue,obj,new_device)))
        threads[i].start()
    for i in range(number_zone):
        threads[i].join()
    if flags[0]==0:
        response={"data":0,"flags":1}
        return response
    response={"data":ue_zone,"flags":0}
    return response


def get_ue_zone():
    global ue_zone
    return ue_zone

def fog_zones_status():
    global ue_zone,zones,clouds
    return zones,clouds


def total_calculation():
    rtx=Calculation()
    total_result=[]
    for i in range(len(ue_zone)):
        edge=ue_zone[i]
        fog_index=edge[0]['assign_resource']
        fog=zones[fog_index]
        total_result.append(rtx.total_result(fog,clouds,edge,fog_index))


    return total_result

def close_program():
    server.flag_server=0
    return 1

# after give request and decode this, this function detect request

class ResourceServer(Server):
    def __init__(self, host, port):
        server_name=" Resource server"
        super().__init__(host, port, service_name=server_name)
    
    def detect_message(self,data):
        if data['request']=="connection":
            return connection(data)
        elif data['request']=="scheduling":
            return scheduling(data)
        elif data['request']=="scheduling_add_ue":
            return scheduling_add_ue(data)
        elif data['request']=="get_ue_zones":
            return get_ue_zone()
        elif data['request']=="fog_zones_stattus":
            return fog_zones_status()
        elif data['request']=="total_calculation":
            return total_calculation()
        elif data['request']=="close_program":
            return close_program()


if __name__=="__main__":
    server = ResourceServer(host="127.0.0.1",port=7002)
    server.server()
    
