from pydantic import BaseModel , Field
from typing import List, Optional
from models.fog_models import FogConfiguration
from models.ue_models import UeConfiguration
from models.cloud_models import CloudConfiguration

class GlobalConfiguration(BaseModel):
    repeat: int
    offloading: int

class ZoneConfiguration(BaseModel):
    zone: bool
    repeating: Optional[int] = Field(default=1)
    ue: Optional[UeConfiguration] = None
    fogs: Optional[FogConfiguration] = None


class Configuration(BaseModel):
    globals: GlobalConfiguration
    zones: List[ZoneConfiguration]
    clouds : Optional[List[CloudConfiguration]] = None
