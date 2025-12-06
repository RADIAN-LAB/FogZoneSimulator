import numpy as np
from services.ue.utilize.Task.task_reader import Task_reader
from typing import List
from services.ue.utilize.Config import Config
from models.ue_models import UeDevicesConfiguration
from models.common_models import DeviceSpecificConfiguration

class Edge:

    # id is id of the UE broker from a zone
    def create_edge_devices_z_z(
        self, id, devices: List[UeDevicesConfiguration], inter_time=0
    ):
        config=Config()
        edge=[]
        edge_devic_list = []  # create a list of the devices
        # the first index is id of the broker
        edge_devic_list = [{'id': id, 'assign_resource': 'noun'}]
        # number of the devices in a UE zone
        for index , device in enumerate(config.create_device_zone(devices)):
            edge_devic_list.append(self.edge(id=id, device=device,inter_time=inter_time,count_num=index))
        return edge_devic_list

    def edge(self, id, device: UeDevicesConfiguration, count_num, inter_time=0):

        device.parentid = id
        device.id =count_num
        device.inter_time=inter_time
        device.specif.parentid = id
        device.specif.id =count_num
        device.specif.inter_time=inter_time
        task_reader =Task_reader()
        device.workflow =task_reader.Select_wf(device_id=device.id,workflow=device.workflow_name)
        self.specification_edge_device(device.specif)
        return device.model_dump(exclude=["device","repeating","workflow_name"])
    def specification_edge_device(self,specif : DeviceSpecificConfiguration):
        default={
            "type" : "Edge",
            "mips" : 1000,
            "ratepermipscost" : 0,
            "con_pow_active" : 200,
            "con_pow_idle" : 50,
            "down_bw" : 1000,
            "down_cost" : .15,
            "down_energy":50,
            "up_bw" : 1000,
            "up_cost" : .15,
            "up_energy":50,
            "memory_size" : 0,
            "memory_cost" : 0,
            "exist_flag" : 0,
            "task_exec_cost":0,
            "cost_transfer":0
            }
        for key , value in default.items():
            if getattr(specif,key) is None:
                setattr(specif,key,value)
# specification of edge device
"""
"id": device id
"type": type of device
"mips": power of process,
"ratepermipscost":cost for each mips of device
"parentid": self.parentid, 
"con_pow_active": value of energy consumption when device is active mode (unit)
 "con_pow_idle":value of energy consumption when device is idle mode (unit) , 
"down_bw": download bandwidth
"down_cost":Cost per download time
"down_energy":energy per download time, 
"up_bw": upload bandwidth
"up_cost":Cost per upload time
"up_energy":energy per upload time,
"memory_cost_unit": Cost per memory time,
"exist_flag": self.exist_flag,
"exec_cost":self.task_exec_cost, 
"memory_size": self.memory_size, 
"time": time of vm when that is starting
"idle_energy":all idle energy cost
"acive_energy":all active energy cost
"cost_process":all process cost
"cost_transfer":all transfer cost
"cost_memory":all memory cost 
"""
