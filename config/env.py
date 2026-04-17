import yaml
import os
class ConfigReader:

    @staticmethod
    def read_config():
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "config",
            "env.yaml"
        )
        with open(config_path,"r") as file:
            return yaml.safe_load(file)
# print(ConfigReader.read_config())