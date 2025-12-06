from pydantic import BaseModel, Field
from typing import Optional
from models.common_models import DeviceSpecificConfiguration

class CloudConfiguration(BaseModel):
    device: Optional[bool] = True
    repeating: Optional[int] = Field(default=1)
    specif: Optional[DeviceSpecificConfiguration] = Field(
        DeviceSpecificConfiguration()
    )
