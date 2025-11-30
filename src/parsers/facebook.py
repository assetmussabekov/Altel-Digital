"""
Парсер для Facebook
"""
import re
from typing import List, Dict, Any
from urllib.parse import urlparse
from .base import BaseParser, Comment
from datetime import datetime

class FacebookParser(BaseParser):
    """Парсер для Facebook"""
    
    def __init__(self):
        super().__init__("facebook")
    
    def validate_url(self, url: str) -> bool:
        """Проверяет корректность Facebook URL"""
        facebook_patterns = [
            r'https?://(?:www\.)?facebook\.com/[^/]+/?$',  # Страница пользователя/группы
            r'https?://(?:www\.)?facebook\.com/[^/]+/posts/\d+',
            r'https?://(?:www\.)?facebook\.com/[^/]+/photos/\d+',
            r'https?://(?:www\.)?facebook\.com/[^/]+/videos/\d+',
            r'https?://(?:www\.)?facebook\.com/groups/[^/]+/permalink/\d+',
            r'https?://(?:www\.)?fb\.com/[^/]+/posts/\d+'
        ]
        
        return any(re.match(pattern, url) for pattern in facebook_patterns)
    
    def fetch_comments(self, url: str, max_comments: int = 100) -> List[Comment]:
        """
        Извлекает комментарии с Facebook поста
        В реальной реализации здесь будет использоваться Facebook Graph API
        """
        if not self.validate_url(url):
            raise ValueError(f"Некорректный Facebook URL: {url}")
        
        # Симуляция парсинга для демонстрации
        sample_comments = [
            Comment(
                text="Отличная акция! Когда будет следующий розыгрыш?",
                author="fb_user1",
                timestamp=datetime.now(),
                likes=12,
                platform="facebook",
                post_id=self._extract_post_id(url),
                comment_id="1"
            ),
            Comment(
                text="Плохо работает интернет в нашем районе",
                author="fb_user2", 
                timestamp=datetime.now(),
                likes=3,
                platform="facebook",
                post_id=self._extract_post_id(url),
                comment_id="2"
            ),
            Comment(
                text="Спасибо за быструю помощь!",
                author="fb_user3",
                timestamp=datetime.now(),
                likes=8,
                platform="facebook",
                post_id=self._extract_post_id(url),
                comment_id="3"
            ),
            Comment(
                text="Купите криптовалюту прямо сейчас!",
                author="spammer_fb",
                timestamp=datetime.now(),
                likes=0,
                platform="facebook",
                post_id=self._extract_post_id(url),
                comment_id="4"
            ),
            Comment(
                text="Қалай интернет қосуға болады?",
                author="kazakh_fb_user",
                timestamp=datetime.now(),
                likes=5,
                platform="facebook",
                post_id=self._extract_post_id(url),
                comment_id="5"
            )
        ]
        
        self.comments = sample_comments[:max_comments]
        return self.comments
    
    def _extract_post_id(self, url: str) -> str:
        """Извлекает ID поста из URL"""
        # Простая реализация для демонстрации
        parsed = urlparse(url)
        path_parts = parsed.path.strip('/').split('/')
        
        # Ищем числовой ID в конце пути
        for part in reversed(path_parts):
            if part.isdigit():
                return part
        
        return "unknown"
