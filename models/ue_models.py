from pydantic import BaseModel, Field
from typing import List, Optional
from models.common_models import DeviceSpecificConfiguration


class UeConfiguration(BaseModel):
    devices: Optional[List[UeDevicesConfiguration]] = None
    add_devices: Optional[List[UeDevicesConfiguration]] = None


class UeDevicesConfiguration(BaseModel):
    device: Optional[bool] = True
    id: Optional[int] = Field(default=None)
    repeating: Optional[int] = Field(default=1)
    parentid: Optional[int] = Field(default=None)
    inter_time: Optional[int] = Field(default=None)
    specif: Optional[DeviceSpecificConfiguration] = Field(
        default=DeviceSpecificConfiguration()
    )
    workflow: Optional[list] = Field(default=None)
    workflow_name: Optional[str] = Field(default=None)
