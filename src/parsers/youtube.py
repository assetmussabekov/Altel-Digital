"""
Парсер для YouTube
"""
import re
from typing import List, Dict, Any
from urllib.parse import urlparse, parse_qs
from .base import BaseParser, Comment
from datetime import datetime

class YouTubeParser(BaseParser):
    """Парсер для YouTube"""
    
    def __init__(self):
        super().__init__("youtube")
    
    def validate_url(self, url: str) -> bool:
        """Проверяет корректность YouTube URL"""
        youtube_patterns = [
            r'https?://(?:www\.)?youtube\.com/@[^/]+/?$',  # Страница канала
            r'https?://(?:www\.)?youtube\.com/@[^/]+/featured/?$',  # Страница канала с featured
            r'https?://(?:www\.)?youtube\.com/user/[^/]+/?$',  # Старая страница канала
            r'https?://(?:www\.)?youtube\.com/channel/[^/]+/?$',  # ID канала
            r'https?://(?:www\.)?youtube\.com/watch\?v=[A-Za-z0-9_-]+',
            r'https?://(?:www\.)?youtu\.be/[A-Za-z0-9_-]+',
            r'https?://(?:www\.)?youtube\.com/shorts/[A-Za-z0-9_-]+'
        ]
        
        return any(re.match(pattern, url) for pattern in youtube_patterns)
    
    def fetch_comments(self, url: str, max_comments: int = 100) -> List[Comment]:
        """
        Извлекает комментарии с YouTube видео
        В реальной реализации здесь будет использоваться YouTube Data API
        """
        if not self.validate_url(url):
            raise ValueError(f"Некорректный YouTube URL: {url}")
        
        video_id = self._extract_video_id(url)
        
        # Симуляция парсинга для демонстрации
        sample_comments = [
            Comment(
                text="Отличное видео! Очень информативно",
                author="viewer1",
                timestamp=datetime.now(),
                likes=15,
                platform="youtube",
                post_id=video_id,
                comment_id="1"
            ),
            Comment(
                text="Как подключить интернет в новом районе?",
                author="viewer2",
                timestamp=datetime.now(),
                likes=8,
                platform="youtube",
                post_id=video_id,
                comment_id="2"
            ),
            Comment(
                text="Ужасное качество связи в вашей сети",
                author="viewer3",
                timestamp=datetime.now(),
                likes=2,
                platform="youtube",
                post_id=video_id,
                comment_id="3"
            ),
            Comment(
                text="Спам! Купите криптовалюту прямо сейчас!",
                author="spammer_bot",
                timestamp=datetime.now(),
                likes=0,
                platform="youtube",
                post_id=video_id,
                comment_id="4"
            ),
            Comment(
                text="Жаңа тарифты қалай алуға болады?",
                author="kazakh_viewer",
                timestamp=datetime.now(),
                likes=12,
                platform="youtube",
                post_id=video_id,
                comment_id="5"
            ),
            Comment(
                text="Спасибо за полезную информацию!",
                author="grateful_user",
                timestamp=datetime.now(),
                likes=25,
                platform="youtube",
                post_id=video_id,
                comment_id="6"
            )
        ]
        
        self.comments = sample_comments[:max_comments]
        return self.comments
    
    def _extract_video_id(self, url: str) -> str:
        """Извлекает ID видео из YouTube URL"""
        parsed = urlparse(url)
        
        if parsed.hostname == 'youtu.be':
            return parsed.path[1:]
        elif parsed.hostname in ['www.youtube.com', 'youtube.com']:
            if parsed.path == '/watch':
                query_params = parse_qs(parsed.query)
                return query_params.get('v', [''])[0]
            elif parsed.path.startswith('/shorts/'):
                return parsed.path.split('/shorts/')[1]
        
        return "unknown"
