"""
Тесты для генератора ответов
"""
import unittest
import sys
import os

# Добавляем путь к src в sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from generators.response import ResponseGenerator, ResponseTemplate
from processors.classifier import CommentType, SentimentType
from processors.language import Language

class TestResponseGenerator(unittest.TestCase):
    """Тесты для генератора ответов"""
    
    def setUp(self):
        self.generator = ResponseGenerator()
    
    def test_response_generation_russian_question(self):
        """Тест генерации ответа на русский вопрос"""
        response = self.generator.generate_response(
            "Как подключить интернет?",
            CommentType.QUESTION,
            SentimentType.NEUTRAL,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)
    
    def test_response_generation_kazakh_question(self):
        """Тест генерации ответа на казахский вопрос"""
        response = self.generator.generate_response(
            "Қалай қосуға болады?",
            CommentType.QUESTION,
            SentimentType.NEUTRAL,
            Language.KAZAKH
        )
        
        self.assertIsNotNone(response)
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)
    
    def test_response_generation_positive_review(self):
        """Тест генерации ответа на позитивный отзыв"""
        response = self.generator.generate_response(
            "Отличный сервис!",
            CommentType.REVIEW,
            SentimentType.POSITIVE,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        self.assertIn("благодар", response.lower())
    
    def test_response_generation_complaint(self):
        """Тест генерации ответа на жалобу"""
        response = self.generator.generate_response(
            "Плохое обслуживание",
            CommentType.COMPLAINT,
            SentimentType.NEGATIVE,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        self.assertIn("извин", response.lower())
    
    def test_response_generation_thanks(self):
        """Тест генерации ответа на благодарность"""
        response = self.generator.generate_response(
            "Спасибо за помощь",
            CommentType.THANKS,
            SentimentType.POSITIVE,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        self.assertIn("спасибо", response.lower())
    
    def test_response_generation_mixed_language(self):
        """Тест генерации ответа для смешанного языка"""
        response = self.generator.generate_response(
            "Спасибо рахмет",
            CommentType.THANKS,
            SentimentType.POSITIVE,
            Language.MIXED
        )
        
        self.assertIsNotNone(response)
        self.assertIsInstance(response, str)
    
    def test_personalization_with_tariff_question(self):
        """Тест персонализации ответа на вопрос о тарифах"""
        response = self.generator.generate_response(
            "Какие тарифы у вас есть?",
            CommentType.QUESTION,
            SentimentType.NEUTRAL,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        # Проверяем, что добавлена информация о сайте
        self.assertIn("сайт", response.lower())
    
    def test_personalization_with_problem_complaint(self):
        """Тест персонализации ответа на жалобу о проблеме"""
        response = self.generator.generate_response(
            "У меня проблема с интернетом",
            CommentType.COMPLAINT,
            SentimentType.NEGATIVE,
            Language.RUSSIAN
        )
        
        self.assertIsNotNone(response)
        # Проверяем, что добавлен номер поддержки
        self.assertIn("поддержк", response.lower())
    
    def test_batch_response_generation(self):
        """Тест генерации ответов для списка комментариев"""
        comments_data = [
            {
                'text': 'Как подключить интернет?',
                'comment_type': CommentType.QUESTION,
                'sentiment': SentimentType.NEUTRAL,
                'language': Language.RUSSIAN
            },
            {
                'text': 'Отличный сервис!',
                'comment_type': CommentType.REVIEW,
                'sentiment': SentimentType.POSITIVE,
                'language': Language.RUSSIAN
            }
        ]
        
        responses = self.generator.generate_batch_responses(comments_data)
        
        self.assertEqual(len(responses), 2)
        self.assertIsNotNone(responses[0])
        self.assertIsNotNone(responses[1])
    
    def test_company_info_access(self):
        """Тест доступа к информации о компании"""
        company_info = self.generator.get_company_info()
        
        self.assertIsInstance(company_info, dict)
        self.assertIn('company_name', company_info)
        self.assertIn('services', company_info)
        self.assertIn('contact_info', company_info)
    
    def test_templates_by_language(self):
        """Тест получения шаблонов по языку"""
        russian_templates = self.generator.get_templates_by_language(Language.RUSSIAN)
        kazakh_templates = self.generator.get_templates_by_language(Language.KAZAKH)
        
        self.assertGreater(len(russian_templates), 0)
        self.assertGreater(len(kazakh_templates), 0)
        
        # Проверяем, что все шаблоны соответствуют языку
        for template in russian_templates:
            self.assertIn(template.language, [Language.RUSSIAN, Language.MIXED])
        
        for template in kazakh_templates:
            self.assertIn(template.language, [Language.KAZAKH, Language.MIXED])
    
    def test_custom_template_addition(self):
        """Тест добавления пользовательского шаблона"""
        initial_count = len(self.generator.templates)
        
        custom_template = ResponseTemplate(
            template="Пользовательский ответ",
            language=Language.RUSSIAN,
            comment_type=CommentType.OTHER,
            sentiment=SentimentType.NEUTRAL,
            priority=1
        )
        
        self.generator.add_custom_template(custom_template)
        
        self.assertEqual(len(self.generator.templates), initial_count + 1)
        self.assertIn(custom_template, self.generator.templates)

if __name__ == '__main__':
    unittest.main()
