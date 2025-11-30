"""
Модуль логирования
"""
import logging
import os
from datetime import datetime
from typing import Optional

class Logger:
    """Класс для настройки и управления логированием"""
    
    def __init__(self, name: str = "ai_moderation_bot", log_level: str = "INFO"):
        self.name = name
        self.log_level = getattr(logging, log_level.upper(), logging.INFO)
        self.logger = self._setup_logger()
    
    def _setup_logger(self) -> logging.Logger:
        """Настраивает логгер"""
        logger = logging.getLogger(self.name)
        logger.setLevel(self.log_level)
        
        # Создаем директорию для логов если её нет
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # Обработчик для файла
        file_handler = logging.FileHandler(
            f"{log_dir}/moderation_bot_{datetime.now().strftime('%Y%m%d')}.log",
            encoding='utf-8'
        )
        file_handler.setLevel(self.log_level)
        
        # Обработчик для консоли
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.log_level)
        
        # Форматтер
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Добавляем обработчики
        if not logger.handlers:
            logger.addHandler(file_handler)
            logger.addHandler(console_handler)
        
        return logger
    
    def info(self, message: str):
        """Логирует информационное сообщение"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Логирует предупреждение"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Логирует ошибку"""
        self.logger.error(message)
    
    def debug(self, message: str):
        """Логирует отладочное сообщение"""
        self.logger.debug(message)
    
    def critical(self, message: str):
        """Логирует критическую ошибку"""
        self.logger.critical(message)
    
    def log_parsing_start(self, url: str, platform: str):
        """Логирует начало парсинга"""
        self.info(f"Начинаем парсинг {platform}: {url}")
    
    def log_parsing_complete(self, url: str, platform: str, comments_count: int):
        """Логирует завершение парсинга"""
        self.info(f"Парсинг {platform} завершен: {url}, собрано комментариев: {comments_count}")
    
    def log_moderation_result(self, comment_text: str, is_moderated: bool, reason: str):
        """Логирует результат модерации"""
        status = "ЗАМОДЕРИРОВАН" if is_moderated else "ПРОШЕЛ МОДЕРАЦИЮ"
        self.info(f"Модерация: {status} - {reason[:50]}...")
    
    def log_classification_result(self, comment_text: str, comment_type: str, sentiment: str):
        """Логирует результат классификации"""
        self.info(f"Классификация: {comment_text[:30]}... -> {comment_type}/{sentiment}")
    
    def log_response_generation(self, comment_text: str, response: Optional[str]):
        """Логирует генерацию ответа"""
        if response:
            self.info(f"Ответ сгенерирован: {comment_text[:30]}... -> {response[:50]}...")
        else:
            self.warning(f"Не удалось сгенерировать ответ для: {comment_text[:30]}...")
    
    def log_export_result(self, filename: str, records_count: int):
        """Логирует результат экспорта"""
        self.info(f"Экспорт завершен: {filename}, записей: {records_count}")

# Глобальный экземпляр логгера
logger = Logger()
