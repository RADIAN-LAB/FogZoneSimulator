from services.resource.utilize.Config import Config
from models.common_models import DeviceSpecificConfiguration
# this class create cloud device for each zone with Custom specifications
class Cloud:

    def create_clouds_device(self):
        config=Config()
        cloud_devic_list = []  # create a list of the devices
        for index, cloud in enumerate(config.create_cloude_device()):
            cloud_devic_list.append(self.clouds(cloud=cloud,count_num=index))
        return cloud_devic_list

    def clouds(self,cloud:DeviceSpecificConfiguration ,count_num):
        cloud.id=count_num
        default={
            "type" : "Cloud",
            "mips" : 2000,
            "ratepermipscost" : 0.96,
            "con_pow_active" : 700,
            "con_pow_idle" : 400,
            "task_exec_cost" :.96,
            "down_bw" : 700,
            "down_energy" :0,
            "down_cost" : .08,
            "up_bw" : 700,
            "up_energy" :0,
            "up_cost" : .8,
            "memory_size" : 0,
            "memory_cost" : 0,
            "exist_flag" : 0,
            "cost_transfer": 0.2,
            "inter_time" : 0
        }
        for key , value in default.items():
            if getattr(cloud , key) is None:
                setattr(cloud , key , value)
        return cloud.model_dump()


# specification of cloud device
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