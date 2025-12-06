from pydantic import BaseModel, Field
from typing import Optional


class DeviceSpecificConfiguration(BaseModel):
    id: Optional[int] = Field(default=None, description="Device ID")
    parentid: Optional[int] = Field(default=None, description="Parent Device ID")
    type: Optional[str] = Field(default=None, description="Type of Device")
    mips: Optional[float] = Field(default=None, description="MIPS of Device")
    ratepermipscost: Optional[float] = Field(default=None, description="Cost per MIPS")
    con_pow_active: Optional[float] = Field(
        default=None, description="Active Power Consumption"
    )
    con_pow_idle: Optional[float] = Field(
        default=None, description="Idle Power Consumption"
    )
    down_bw: Optional[float] = Field(default=None, description="Download Bandwidth")
    down_cost: Optional[float] = Field(default=None, description="Download Cost")
    down_energy: Optional[float] = Field(
        default=None, description="Download Energy Consumption"
    )
    up_bw: Optional[float] = Field(default=None, description="Upload Bandwidth")
    up_cost: Optional[float] = Field(default=None, description="Upload Cost")
    up_energy: Optional[float] = Field(
        default=None, description="Upload Energy Consumption"
    )
    memory_size: Optional[float] = Field(default=None, description="Memory Size")
    memory_cost: Optional[float] = Field(
        default=None, description="Memory Cost per Unit"
    )
    exist_flag: Optional[float] = Field(default=None, description="Existence Flag")
    task_exec_cost: Optional[float] = Field(
        default=None, description="Task Execution Cost"
    )
    cost_transfer: Optional[float] = Field(
        default=None, description="Cost of Data Transfer"
    )
    inter_time: Optional[float] = Field(default=None, description="Inter Time")

    memory_cost_unit : Optional[float] = Field(default=0)
    exec_cost : Optional[float] = Field(default=0)
    time : Optional[float] = Field(default=0)
    idle_energy : Optional[float] = Field(default=0)
    active_energy : Optional[float] = Field(default=0)
    cost_process : Optional[float] = Field(default=0)
    cost_transfer : Optional[float] = Field(default=0)
    cost_memory : Optional[float] = Field(default=0)
    total_energy : Optional[float] = Field(default=0)
    total_cost : Optional[float] = Field(default=0)
    assigned_mips : Optional[float] = Field(default=0)
