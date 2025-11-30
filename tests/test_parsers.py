"""
Тесты для парсеров социальных сетей
"""
import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Добавляем путь к src в sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from parsers.instagram import InstagramParser
from parsers.youtube import YouTubeParser
from parsers.base import Comment
from datetime import datetime

class TestInstagramParser(unittest.TestCase):
    """Тесты для Instagram парсера"""
    
    def setUp(self):
        self.parser = InstagramParser()
    
    def test_validate_url_valid_instagram_post(self):
        """Тест валидации корректного Instagram URL"""
        valid_urls = [
            "https://www.instagram.com/p/ABC123/",
            "https://instagram.com/reel/XYZ789/",
            "https://www.instagram.com/tv/DEF456/"
        ]
        
        for url in valid_urls:
            with self.subTest(url=url):
                self.assertTrue(self.parser.validate_url(url))
    
    def test_validate_url_invalid_urls(self):
        """Тест валидации некорректных URL"""
        invalid_urls = [
            "https://www.facebook.com/post/123",
            "https://www.youtube.com/watch?v=123",
            "https://www.instagram.com/user/profile",
            "not_a_url"
        ]
        
        for url in invalid_urls:
            with self.subTest(url=url):
                self.assertFalse(self.parser.validate_url(url))
    
    def test_extract_post_id(self):
        """Тест извлечения ID поста"""
        test_cases = [
            ("https://www.instagram.com/p/ABC123/", "ABC123"),
            ("https://instagram.com/reel/XYZ789/", "XYZ789"),
            ("https://www.instagram.com/tv/DEF456/", "DEF456")
        ]
        
        for url, expected_id in test_cases:
            with self.subTest(url=url):
                post_id = self.parser._extract_post_id(url)
                self.assertEqual(post_id, expected_id)
    
    def test_fetch_comments_structure(self):
        """Тест структуры возвращаемых комментариев"""
        url = "https://www.instagram.com/p/test123/"
        comments = self.parser.fetch_comments(url, max_comments=5)
        
        self.assertIsInstance(comments, list)
        self.assertGreater(len(comments), 0)
        
        for comment in comments:
            self.assertIsInstance(comment, Comment)
            self.assertIsInstance(comment.text, str)
            self.assertIsInstance(comment.author, str)
            self.assertIsInstance(comment.timestamp, datetime)
            self.assertEqual(comment.platform, "instagram")

class TestYouTubeParser(unittest.TestCase):
    """Тесты для YouTube парсера"""
    
    def setUp(self):
        self.parser = YouTubeParser()
    
    def test_validate_url_valid_youtube_urls(self):
        """Тест валидации корректных YouTube URL"""
        valid_urls = [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://youtu.be/dQw4w9WgXcQ",
            "https://www.youtube.com/shorts/ABC123"
        ]
        
        for url in valid_urls:
            with self.subTest(url=url):
                self.assertTrue(self.parser.validate_url(url))
    
    def test_validate_url_invalid_urls(self):
        """Тест валидации некорректных URL"""
        invalid_urls = [
            "https://www.instagram.com/p/123/",
            "https://www.facebook.com/video/123",
            "not_a_url"
        ]
        
        for url in invalid_urls:
            with self.subTest(url=url):
                self.assertFalse(self.parser.validate_url(url))
    
    def test_extract_video_id(self):
        """Тест извлечения ID видео"""
        test_cases = [
            ("https://www.youtube.com/watch?v=dQw4w9WgXcQ", "dQw4w9WgXcQ"),
            ("https://youtu.be/dQw4w9WgXcQ", "dQw4w9WgXcQ"),
            ("https://www.youtube.com/shorts/ABC123", "ABC123")
        ]
        
        for url, expected_id in test_cases:
            with self.subTest(url=url):
                video_id = self.parser._extract_video_id(url)
                self.assertEqual(video_id, expected_id)
    
    def test_fetch_comments_structure(self):
        """Тест структуры возвращаемых комментариев"""
        url = "https://www.youtube.com/watch?v=test123"
        comments = self.parser.fetch_comments(url, max_comments=5)
        
        self.assertIsInstance(comments, list)
        self.assertGreater(len(comments), 0)
        
        for comment in comments:
            self.assertIsInstance(comment, Comment)
            self.assertIsInstance(comment.text, str)
            self.assertIsInstance(comment.author, str)
            self.assertIsInstance(comment.timestamp, datetime)
            self.assertEqual(comment.platform, "youtube")

if __name__ == '__main__':
    unittest.main()
