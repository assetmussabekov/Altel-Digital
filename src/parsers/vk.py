"""
Парсер для VKontakte
"""
import re
from typing import List, Dict, Any
from urllib.parse import urlparse, parse_qs
from .base import BaseParser, Comment
from datetime import datetime

class VKParser(BaseParser):
    """Парсер для VKontakte"""
    
    def __init__(self):
        super().__init__("vk")
    
    def validate_url(self, url: str) -> bool:
        """Проверяет корректность VK URL"""
        vk_patterns = [
            r'https?://(?:www\.)?vk\.com/[^/]+/?$',  # Страница пользователя/группы
            r'https?://(?:www\.)?vk\.com/wall-\d+_\d+',
            r'https?://(?:www\.)?vk\.com/[^/]+\?w=wall-\d+_\d+',
            r'https?://(?:www\.)?vk\.com/[^/]+/posts/\d+',
            r'https?://(?:www\.)?vk\.com/[^/]+/photos/\d+',
            r'https?://(?:www\.)?vk\.com/[^/]+/videos/\d+'
        ]
        
        return any(re.match(pattern, url) for pattern in vk_patterns)
    
    def fetch_comments(self, url: str, max_comments: int = 100) -> List[Comment]:
        """
        Извлекает комментарии с VK поста
        В реальной реализации здесь будет использоваться VK API
        """
        if not self.validate_url(url):
            raise ValueError(f"Некорректный VK URL: {url}")
        
        # Симуляция парсинга для демонстрации
        sample_comments = [
            Comment(
                text="Крутой пост! Подскажите, как подключить 5G?",
                author="vk_user1",
                timestamp=datetime.now(),
                likes=15,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="1"
            ),
            Comment(
                text="Ужасное качество связи в центре города",
                author="vk_user2", 
                timestamp=datetime.now(),
                likes=2,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="2"
            ),
            Comment(
                text="Благодарю за отличный сервис!",
                author="vk_user3",
                timestamp=datetime.now(),
                likes=20,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="3"
            ),
            Comment(
                text="Спам! Заработайте миллион за день!",
                author="spammer_vk",
                timestamp=datetime.now(),
                likes=0,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="4"
            ),
            Comment(
                text="Жаңа тарифты қалай алуға болады?",
                author="kazakh_vk_user",
                timestamp=datetime.now(),
                likes=7,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="5"
            ),
            Comment(
                text="Отличная работа команды поддержки!",
                author="vk_user4",
                timestamp=datetime.now(),
                likes=18,
                platform="vk",
                post_id=self._extract_post_id(url),
                comment_id="6"
            )
        ]
        
        self.comments = sample_comments[:max_comments]
        return self.comments
    
    def _extract_post_id(self, url: str) -> str:
        """Извлекает ID поста из URL"""
        parsed = urlparse(url)
        
        # Ищем wall ID в пути
        wall_match = re.search(r'wall-(\d+_\d+)', url)
        if wall_match:
            return wall_match.group(1)
        
        # Ищем posts ID
        posts_match = re.search(r'/posts/(\d+)', url)
        if posts_match:
            return posts_match.group(1)
        
        # Ищем в query параметрах
        query_params = parse_qs(parsed.query)
        if 'w' in query_params:
            w_value = query_params['w'][0]
            wall_match = re.search(r'wall-(\d+_\d+)', w_value)
            if wall_match:
                return wall_match.group(1)
        
        return "unknown"
