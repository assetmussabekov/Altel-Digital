"""
Парсер для Instagram
"""
import re
import time
import requests
from typing import List, Dict, Any
from urllib.parse import urlparse
from .base import BaseParser, Comment
from datetime import datetime

class InstagramParser(BaseParser):
    """Парсер для Instagram"""
    
    def __init__(self):
        super().__init__("instagram")
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def validate_url(self, url: str) -> bool:
        """Проверяет корректность Instagram URL"""
        instagram_patterns = [
            r'https?://(?:www\.)?instagram\.com/[^/]+/?$',  # Страница пользователя
            r'https?://(?:www\.)?instagram\.com/p/[A-Za-z0-9_-]+/?',
            r'https?://(?:www\.)?instagram\.com/reel/[A-Za-z0-9_-]+/?',
            r'https?://(?:www\.)?instagram\.com/tv/[A-Za-z0-9_-]+/?'
        ]
        
        return any(re.match(pattern, url) for pattern in instagram_patterns)
    
    def fetch_comments(self, url: str, max_comments: int = 100) -> List[Comment]:
        """
        Извлекает комментарии с Instagram поста
        В реальной реализации здесь будет использоваться Instagram API или web scraping
        """
        if not self.validate_url(url):
            raise ValueError(f"Некорректный Instagram URL: {url}")
        
        # Симуляция парсинга для демонстрации
        # В реальном проекте здесь будет код для работы с Instagram API
        sample_comments = [
            Comment(
                text="Отличный пост! 👍",
                author="user1",
                timestamp=datetime.now(),
                likes=5,
                platform="instagram",
                post_id=self._extract_post_id(url),
                comment_id="1"
            ),
            Comment(
                text="Когда будет доступен новый тариф?",
                author="user2", 
                timestamp=datetime.now(),
                likes=2,
                platform="instagram",
                post_id=self._extract_post_id(url),
                comment_id="2"
            ),
            Comment(
                text="Плохое обслуживание в вашем офисе",
                author="user3",
                timestamp=datetime.now(),
                likes=0,
                platform="instagram", 
                post_id=self._extract_post_id(url),
                comment_id="3"
            ),
            Comment(
                text="Спам спам спам купите сейчас!!!",
                author="spammer",
                timestamp=datetime.now(),
                likes=0,
                platform="instagram",
                post_id=self._extract_post_id(url),
                comment_id="4"
            ),
            Comment(
                text="Қазақстанда қандай тариф бар?",
                author="kazakh_user",
                timestamp=datetime.now(),
                likes=3,
                platform="instagram",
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
        if len(path_parts) >= 2 and path_parts[0] in ['p', 'reel', 'tv']:
            return path_parts[1]
        return "unknown"
    
    def _make_request(self, url: str) -> Dict[str, Any]:
        """Выполняет HTTP запрос с обработкой ошибок"""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Ошибка запроса к Instagram: {e}")
            return {}
