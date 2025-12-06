from pydantic import BaseModel, Field
from typing import List, Optional
from models.common_models import DeviceSpecificConfiguration


class FogConfiguration(BaseModel):
    devices: Optional[List[FogDeviceConfiguration]] = None


class FogDeviceConfiguration(BaseModel):
    device: Optional[bool] = True
    repeating: Optional[int] = Field(default=1)
    specif: Optional[DeviceSpecificConfiguration] = Field(DeviceSpecificConfiguration())
