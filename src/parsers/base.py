"""
Базовый класс для парсеров социальных сетей
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Comment:
    """Структура данных для комментария"""
    text: str
    author: str
    timestamp: datetime
    likes: int = 0
    replies: int = 0
    platform: str = ""
    post_id: str = ""
    comment_id: str = ""

class BaseParser(ABC):
    """Базовый абстрактный класс для парсеров"""
    
    def __init__(self, platform: str):
        self.platform = platform
        self.comments: List[Comment] = []
    
    @abstractmethod
    def fetch_comments(self, url: str, max_comments: int = 100) -> List[Comment]:
        """
        Извлекает комментарии с указанной страницы
        
        Args:
            url: URL страницы/поста
            max_comments: Максимальное количество комментариев для извлечения
            
        Returns:
            Список объектов Comment
        """
        pass
    
    @abstractmethod
    def validate_url(self, url: str) -> bool:
        """
        Проверяет корректность URL для данной платформы
        
        Args:
            url: URL для проверки
            
        Returns:
            True если URL корректен, False иначе
        """
        pass
    
    def get_metadata(self, url: str) -> Dict[str, Any]:
        """
        Извлекает метаданные поста
        
        Args:
            url: URL поста
            
        Returns:
            Словарь с метаданными
        """
        return {
            'platform': self.platform,
            'url': url,
            'parsed_at': datetime.now(),
            'total_comments': len(self.comments)
        }
    
    def clear_comments(self):
        """Очищает список комментариев"""
        self.comments.clear()
