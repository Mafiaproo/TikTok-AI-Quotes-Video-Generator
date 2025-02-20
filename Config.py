import json
import os

class ConfigManager:
    def __init__(self, file_name='config.json'):
        self.file_name = file_name
        if not os.path.exists(self.file_name):
            with open(self.file_name, "w") as file:
                json.dump({}, file)

    def _load_config(self):
        with open(self.file_name, "r") as file:
            return json.load(file)

    def _save_config(self, config):
        with open(self.file_name, "w") as file:
            json.dump(config, file, indent=3)

    def setParam(self, key: str, value):
        config = self._load_config()
        keys = key.split(".")
        sub_config = config
        
        for k in keys[:-1]:
            if k not in sub_config or not isinstance(sub_config[k], dict):
                sub_config[k] = {}
            sub_config = sub_config[k]
        
        sub_config[keys[-1]] = value
        self._save_config(config)

    def getParam(self, key: str):
        config = self._load_config()
        keys = key.split(".")
        sub_config = config
        
        for k in keys:
            if k not in sub_config:
                return None  # Retourne None si la clé n'existe pas
            sub_config = sub_config[k]
        
        return sub_config
