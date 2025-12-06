from typing import List
from typing import Generator
from configs.Config import Config as CF
from models.ue_models import UeConfiguration , UeDevicesConfiguration


class Config(CF):
    def create_ue_zone(self) -> Generator[UeConfiguration]:
        for zone in self.configs.zones:
            if zone.zone:
                for i in range(zone.repeating):
                    yield zone.ue
    def create_device_zone(
        self, devices: List[UeDevicesConfiguration]
    ) -> Generator[UeDevicesConfiguration]:
        for device in devices:
            if device.device:
                for i in range(device.repeating):
                    yield device
            


# Initialize the config (to be used in other modules)
