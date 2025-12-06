import numpy as np
from services.broker.utilize.send_message import send_message
from services.broker.utilize.algorithm.UE_FOG_assign import algorithm as A_alorithm
from services.broker.utilize.algorithm.Assign_new_device import Algorithm as new_device_algorithm
from common.connection import Server

number_zone=0
flag_zone=[] #this flag be used for each resource zone and specific interupt
threads_zone=[]
current_time=0
inter_time=[]
flag_sever=1
def intial_scheduling(Data):
    global threads_zone,number_zone, flag_zone, current_time,inter_time
    number_zone=Data["number_zone"]
    flag_zone=np.ones(number_zone)
    inter_time=Data["inter_time"]
    #this function is for intialazing fog-zones and inter time.
    response=send_message('127.0.0.1',7002,{"request":"connection","numbers_zone":number_zone,"flags":flag_zone,"inter_time":inter_time,"data":Data["data"]})
    response=A_alorithm(Data["data"],response)
    #response=send_message('127.0.0.1',3,{"request":"scheduling","time":current_time,"data":Data["data"]})
    return response   

def interrupt(Data):
    pass


def scheduling(Data):

    response=send_message('127.0.0.1',7002,{"request":"scheduling","inter_time":inter_time,"data":Data["data"]})
    return response    


def scheduling_add_ue(Data):
    response=send_message('127.0.0.1',7002,{"request":"scheduling_add_ue","zone_id":Data["id"],"data":Data["data"]})
    return response

def get_ue_zone(Data):
    response=send_message('127.0.0.1',7002,{"request":"get_ue_zones","data":Data})
    return response

def close_program():
    server.flag_server = 0
    return 1


def assign_new_device(data):
    fog_zones,clouds=send_message('127.0.0.1',7002,{"request":"fog_zones_stattus","data":data})
    Algorithm=new_device_algorithm()
    zone_id=Algorithm.random_time(0,data["number_zone"]-1)
    return zone_id

class BrokerServer(Server):
    def __init__(self, host, port):
        server_name = " Broker server"
        super().__init__(host, port, service_name=server_name)


    def detect_message(self,data):

        if data["request"] == "intial_scheduling":
            return intial_scheduling(data)
        elif data["request"] == "scheduling":
            return scheduling(data)
        elif data["request"] == "scheduling_add_ue":
            return scheduling_add_ue(data)
        elif data["request"] == "zone_status":
            pass
        elif data["request"] == "get_ue_zones":
            return get_ue_zone(data)
        elif data["request"] == "none":
            pass
        elif data["request"] == "assign_new_device":
            return assign_new_device(data)
        elif data["request"] == "close_program":
            return close_program()


if __name__ == "__main__":
    server = BrokerServer(host="127.0.0.1", port=7001)
    server.server()
