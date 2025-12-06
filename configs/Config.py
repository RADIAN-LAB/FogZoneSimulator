import os
import yaml
from models.basse_models import Configuration
class Config:
    configs: Configuration = None
    def __init__(self, config_file='config.yaml'):
        path=os.path.join(os.getcwd(),"configs",config_file)
        self.load_yaml_config(path)
    @classmethod
    def load_yaml_config(cls, config_file):

        if not os.path.exists(config_file):
            raise FileNotFoundError(
                f"Configuration file '{config_file}' not found."
            )
            
        if cls.configs is None:
            with open(config_file, "r") as f:
                rew_data= yaml.safe_load(f)
            cls.configs =Configuration(**rew_data) 

