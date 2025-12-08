from configs.Config import Config as CF
from models.basse_models import ZoneConfiguration
from models.cloud_models import CloudConfiguration
from models.fog_models import FogConfiguration
from models.common_models import DeviceSpecificConfiguration
from typing import List, Generator
class Config(CF):
    def create_cloude_device(self)-> Generator[DeviceSpecificConfiguration]:
        for cloud in self.configs.clouds:
            if cloud.device:
                for _ in range(cloud.repeating):
                    yield cloud.specif

    def create_fog_zone(self) -> Generator[FogConfiguration]:
        for zone in self.configs.zones:
            for _ in range(zone.repeating):
                if zone.zone and zone.fogs!=[]:
                    yield zone.fogs

    def create_fog_device_in_zone(self, fogs: FogConfiguration) -> Generator[DeviceSpecificConfiguration]:
            for fog in fogs.devices:
                if fog.device:
                    for _ in range(fog.repeating):
                        yield fog.specif


# Initialize the config (to be used in other modules)
