import configparser
import os
import yaml
from models import Configuration


class Config:
    def __init__(self, config_file="config.ini"):
        config_path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "../../" + config_file)
        )
        self.config_file = config_path
        self.config: Configuration = None
        self.load_config()

    def load_config(self):
        if not os.path.exists(self.config_file):
            raise FileNotFoundError(
                f"Configuration file '{self.config_file}' not found."
            )

        self.config = configparser.ConfigParser()
        self.config.read(self.config_file)

    def get_config(self, section, name, type=""):
        if type == "":
            return self.config.getint(section, name)
        else:
            return self.config.get(section, name)

    def load_yaml_config(self, yaml_file):

        if not os.path.exists(self.config_file):
            raise FileNotFoundError(
                f"Configuration file '{self.config_file}' not found."
            )
        with open(yaml_file, "r") as f:
            rew_data = yaml.safe_load(f)
        self.config = Configuration(**rew_data["globals"])


# Initialize the config (to be used in other modules)
