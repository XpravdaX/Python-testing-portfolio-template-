import os
import yaml
import json
from typing import Dict, Any

class ConfigManager:
    """Управление конфигурацией тестов"""
    
    def __init__(self, config_file=None):
        self.config = {}
        if config_file:
            self.load_config(config_file)
    
    def load_config(self, config_file: str):
        """Загрузка конфигурации из файла"""
        ext = os.path.splitext(config_file)[1].lower()
        
        if ext == '.json':
            with open(config_file, 'r') as f:
                self.config = json.load(f)
        elif ext in ['.yaml', '.yml']:
            with open(config_file, 'r') as f:
                self.config = yaml.safe_load(f)
        else:
            raise ValueError(f"Unsupported config file format: {ext}")
    
    def get(self, key: str, default=None) -> Any:
        """Получение значения конфигурации"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Установка значения конфигурации"""
        self.config[key] = value
    
    def save(self, config_file: str):
        """Сохранение конфигурации в файл"""
        ext = os.path.splitext(config_file)[1].lower()
        
        if ext == '.json':
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
        elif ext in ['.yaml', '.yml']:
            with open(config_file, 'w') as f:
                yaml.dump(self.config, f)
        else:
            raise ValueError(f"Unsupported config file format: {ext}")