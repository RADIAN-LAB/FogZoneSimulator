import torch
import torch.nn as nn
import torch.nn.functional as fn
from tqdm import tqdm
from matplotlib import pyplot as plt
import pandas as pd
import numpy as np


class DQNNetwork(nn.Module):
    def __init__(self, input,h1,h2,output):
        super().__init__()
        self.layers=nn.Sequential(
            nn.Linear(input,h1),
            nn.ReLU(),
            nn.Linear(h1,h2),
            nn.ReLU(),
            nn.Linear(h2,output)
        )
    
    def forward(self,x):
        return self.layers(x)
        

class DQN:
    def __init__(self,Resource_list,job_list,ue_zone):
        self.Resource_list=Resource_list
        self.job_list=job_list
        self.ue_zone=ue_zone
        self.convert_joblist_to_tasklist()
    def pr(self):
        print(f"\n\n\n\n resource = {self.Resource_list[0]} \n\n\n\n  joblist = {self.Job_list} \n\n\n\n  ue_zone = {self.ue_zone}")
             
    def specific_task(self,id):
        return self.task_list[id]    
    def convert_joblist_to_tasklist(self):
        task_list=[]
        for device_id, task_id in self.job_list:
           task_list.append(self.ue_zone[device_id+1]["workflow"][self.convert_task_id(task_id)])
           self.task_list=task_list
    def convert_task_id(self,task_id):
        for i in range(len(task_id)):
                if task_id[i].isalpha() or task_id[i] == "0":
                # اگر آخرین کاراکتره و همچنان حرف یا صفره
                    if i == len(task_id) - 1:
                        task_id=0
                else:
                    task_id =int(task_id[i:])
                    break
        return task_id 
    
    
    
