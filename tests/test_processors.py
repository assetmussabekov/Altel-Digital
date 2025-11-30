"""
Тесты для модулей обработки комментариев
"""
import unittest
import sys
import os

# Добавляем путь к src в sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from processors.moderator import ContentModerator, ModerationResult
from processors.classifier import CommentClassifier, CommentType, SentimentType
from processors.language import LanguageDetector, Language

class TestContentModerator(unittest.TestCase):
    """Тесты для модератора контента"""
    
    def setUp(self):
        self.moderator = ContentModerator()
    
    def test_spam_detection(self):
        """Тест детекции спама"""
        spam_texts = [
            "Купите сейчас со скидкой 50%!",
            "Заработать деньги быстро без вложений",
            "Криптовалюта инвестиции с прибылью"
        ]
        
        for text in spam_texts:
            with self.subTest(text=text):
                result = self.moderator.moderate_comment(text)
                self.assertTrue(result.is_spam)
                self.assertGreater(result.spam_score, 0.5)
    
    def test_profanity_detection(self):
        """Тест детекции нецензурной лексики"""
        profanity_texts = [
            "Это полная хуйня",
            "Ты идиот",
            "Ақымақ адам"  # казахский
        ]
        
        for text in profanity_texts:
            with self.subTest(text=text):
                result = self.moderator.moderate_comment(text)
                self.assertTrue(result.is_profanity)
                self.assertGreater(result.profanity_score, 0.5)
    
    def test_toxicity_detection(self):
        """Тест детекции токсичности"""
        toxic_texts = [
            "Ненавижу эту компанию",
            "Ужасное обслуживание",
            "Жаман қызмет"  # казахский
        ]
        
        for text in toxic_texts:
            with self.subTest(text=text):
                result = self.moderator.moderate_comment(text)
                self.assertTrue(result.is_toxic)
                self.assertGreater(result.toxicity_score, 0.5)
    
    def test_clean_content(self):
        """Тест чистого контента"""
        clean_texts = [
            "Отличный сервис, рекомендую",
            "Спасибо за помощь",
            "Жақсы қызмет"  # казахский
        ]
        
        for text in clean_texts:
            with self.subTest(text=text):
                result = self.moderator.moderate_comment(text)
                self.assertFalse(result.is_spam)
                self.assertFalse(result.is_profanity)
                self.assertFalse(result.is_toxic)

class TestCommentClassifier(unittest.TestCase):
    """Тесты для классификатора комментариев"""
    
    def setUp(self):
        self.classifier = CommentClassifier()
    
    def test_question_classification(self):
        """Тест классификации вопросов"""
        question_texts = [
            "Как подключить интернет?",
            "Когда будет доступен новый тариф?",
            "Қалай қосуға болады?"  # казахский
        ]
        
        for text in question_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.comment_type, CommentType.QUESTION)
    
    def test_review_classification(self):
        """Тест классификации отзывов"""
        review_texts = [
            "Отличный сервис, рекомендую",
            "Плохое качество связи",
            "Жақсы қызмет"  # казахский
        ]
        
        for text in review_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.comment_type, CommentType.REVIEW)
    
    def test_complaint_classification(self):
        """Тест классификации жалоб"""
        complaint_texts = [
            "Проблема с интернетом",
            "Не работает связь",
            "Мәселе бар"  # казахский
        ]
        
        for text in complaint_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.comment_type, CommentType.COMPLAINT)
    
    def test_thanks_classification(self):
        """Тест классификации благодарностей"""
        thanks_texts = [
            "Спасибо за помощь",
            "Благодарю за поддержку",
            "Рахмет"  # казахский
        ]
        
        for text in thanks_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.comment_type, CommentType.THANKS)
    
    def test_sentiment_classification(self):
        """Тест классификации тональности"""
        positive_texts = ["Отлично", "Хорошо", "Жақсы"]
        negative_texts = ["Плохо", "Ужасно", "Жаман"]
        neutral_texts = ["Информация", "Данные", "Мәлімет"]
        
        for text in positive_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.sentiment, SentimentType.POSITIVE)
        
        for text in negative_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.sentiment, SentimentType.NEGATIVE)
        
        for text in neutral_texts:
            with self.subTest(text=text):
                result = self.classifier.classify_comment(text)
                self.assertEqual(result.sentiment, SentimentType.NEUTRAL)

class TestLanguageDetector(unittest.TestCase):
    """Тесты для детектора языка"""
    
    def setUp(self):
        self.detector = LanguageDetector()
    
    def test_russian_detection(self):
        """Тест определения русского языка"""
        russian_texts = [
            "Как подключить интернет?",
            "Отличный сервис",
            "Спасибо за помощь"
        ]
        
        for text in russian_texts:
            with self.subTest(text=text):
                result = self.detector.detect_language(text)
                self.assertEqual(result.language, Language.RUSSIAN)
                self.assertGreater(result.confidence, 0.3)
    
    def test_kazakh_detection(self):
        """Тест определения казахского языка"""
        kazakh_texts = [
            "Қалай қосуға болады?",
            "Жақсы қызмет",
            "Рахмет"
        ]
        
        for text in kazakh_texts:
            with self.subTest(text=text):
                result = self.detector.detect_language(text)
                self.assertEqual(result.language, Language.KAZAKH)
                self.assertGreater(result.confidence, 0.3)
    
    def test_mixed_language_detection(self):
        """Тест определения смешанного языка"""
        mixed_texts = [
            "Спасибо рахмет",
            "Жақсы сервис",
            "Рахмет за помощь"
        ]
        
        for text in mixed_texts:
            with self.subTest(text=text):
                result = self.detector.detect_language(text)
                self.assertEqual(result.language, Language.MIXED)
    
    def test_emoji_extraction(self):
        """Тест извлечения эмодзи"""
        text_with_emojis = "Отлично! 👍 Спасибо! 😊"
        emojis = self.detector.extract_emojis(text_with_emojis)
        
        self.assertGreater(len(emojis), 0)
        self.assertIn("👍", emojis)
        self.assertIn("😊", emojis)
    
    def test_text_cleaning(self):
        """Тест очистки текста"""
        dirty_text = "  Отлично!!!   Спасибо??   "
        cleaned_text = self.detector.clean_text(dirty_text)
        
        self.assertEqual(cleaned_text, "Отлично! Спасибо?")

if __name__ == '__main__':
    unittest.main()
