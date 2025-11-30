"""
Конфигурация приложения для AI-бота модерации социальных сетей
"""
import os
import yaml
from typing import Dict, Any

class Config:
    """Класс для управления конфигурацией приложения"""
    
    def __init__(self, config_path: str = "config/settings.yaml"):
        self.config_path = config_path
        self.settings = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Загружает конфигурацию из YAML файла"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as file:
                    return yaml.safe_load(file) or {}
            else:
                return self._get_default_config()
        except Exception as e:
            print(f"Ошибка загрузки конфигурации: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Возвращает конфигурацию по умолчанию"""
        return {
            'parsing': {
                'instagram': {
                    'enabled': True,
                    'rate_limit': 60,  # запросов в минуту
                    'max_comments': 1000
                },
                'youtube': {
                    'enabled': True,
                    'rate_limit': 100,
                    'max_comments': 1000
                }
            },
            'moderation': {
                'spam_threshold': 0.7,
                'toxicity_threshold': 0.6,
                'profanity_threshold': 0.8
            },
            'classification': {
                'sentiment_model': 'vader',
                'category_model': 'rule_based'
            },
            'generation': {
                'max_response_length': 200,
                'temperature': 0.7
            },
            'languages': {
                'supported': ['ru', 'kk'],
                'default': 'ru'
            },
            'export': {
                'formats': ['csv', 'excel'],
                'default_format': 'excel'
            }
        }
    
    def get(self, key: str, default=None):
        """Получает значение конфигурации по ключу"""
        keys = key.split('.')
        value = self.settings
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """Устанавливает значение конфигурации"""
        keys = key.split('.')
        config = self.settings
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value

# Глобальный экземпляр конфигурации
config = Config()
