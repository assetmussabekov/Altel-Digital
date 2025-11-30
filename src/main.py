"""
Основной файл AI-бота для модерации социальных сетей
"""
import argparse
import sys
import time
from typing import List, Dict, Any, Optional
from datetime import datetime

# Импорты модулей
from src.config import config
from src.parsers.instagram import InstagramParser
from src.parsers.youtube import YouTubeParser
from src.parsers.facebook import FacebookParser
from src.parsers.vk import VKParser
from src.processors.moderator import ContentModerator
from src.processors.classifier import CommentClassifier
from src.processors.language import LanguageDetector
from src.generators.response import ResponseGenerator
from src.utils.logger import logger
from src.utils.data_handler import DataHandler
from src.utils.exporter import DataExporter

class AIModerationBot:
    """Основной класс AI-бота для модерации социальных сетей"""
    
    def __init__(self):
        self.instagram_parser = InstagramParser()
        self.youtube_parser = YouTubeParser()
        self.facebook_parser = FacebookParser()
        self.vk_parser = VKParser()
        self.moderator = ContentModerator()
        self.classifier = CommentClassifier()
        self.language_detector = LanguageDetector()
        self.response_generator = ResponseGenerator()
        self.data_handler = DataHandler()
        self.exporter = DataExporter()
        
        self.results = []
    
    def parse_url(self, url: str) -> Optional[List[Dict[str, Any]]]:
        """
        Парсит комментарии с указанного URL
        
        Args:
            url: URL страницы/поста
            
        Returns:
            Список комментариев или None при ошибке
        """
        logger.log_parsing_start(url, "unknown")
        
        comments = []
        
        # Определяем платформу и парсим
        if self.instagram_parser.validate_url(url):
            try:
                comments = self.instagram_parser.fetch_comments(url)
                logger.log_parsing_complete(url, "Instagram", len(comments))
            except Exception as e:
                logger.error(f"Ошибка парсинга Instagram: {e}")
                return None
        
        elif self.youtube_parser.validate_url(url):
            try:
                comments = self.youtube_parser.fetch_comments(url)
                logger.log_parsing_complete(url, "YouTube", len(comments))
            except Exception as e:
                logger.error(f"Ошибка парсинга YouTube: {e}")
                return None
        
        elif self.facebook_parser.validate_url(url):
            try:
                comments = self.facebook_parser.fetch_comments(url)
                logger.log_parsing_complete(url, "Facebook", len(comments))
            except Exception as e:
                logger.error(f"Ошибка парсинга Facebook: {e}")
                return None
        
        elif self.vk_parser.validate_url(url):
            try:
                comments = self.vk_parser.fetch_comments(url)
                logger.log_parsing_complete(url, "VKontakte", len(comments))
            except Exception as e:
                logger.error(f"Ошибка парсинга VKontakte: {e}")
                return None
        
        else:
            logger.error(f"Неподдерживаемый URL: {url}")
            return None
        
        # Конвертируем в словари
        comments_data = []
        for comment in comments:
            comment_dict = {
                'text': comment.text,
                'author': comment.author,
                'timestamp': comment.timestamp,
                'likes': comment.likes,
                'replies': comment.replies,
                'platform': comment.platform,
                'post_id': comment.post_id,
                'comment_id': comment.comment_id
            }
            comments_data.append(comment_dict)
        
        return comments_data
    
    def process_comments(self, comments_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Обрабатывает комментарии (модерация, классификация, определение языка)
        
        Args:
            comments_data: Список данных комментариев
            
        Returns:
            Список обработанных комментариев
        """
        processed_comments = []
        
        for comment_data in comments_data:
            try:
                # Подготавливаем данные
                prepared_comment = self.data_handler.prepare_comment_for_analysis(comment_data)
                
                # Модерация
                moderation_result = self.moderator.moderate_comment(comment_data['text'])
                prepared_comment.update({
                    'is_spam': moderation_result.is_spam,
                    'is_toxic': moderation_result.is_toxic,
                    'is_profanity': moderation_result.is_profanity,
                    'spam_score': moderation_result.spam_score,
                    'toxicity_score': moderation_result.toxicity_score,
                    'profanity_score': moderation_result.profanity_score,
                    'moderation_reason': moderation_result.moderation_reason,
                    'is_moderated': moderation_result.is_spam or moderation_result.is_toxic or moderation_result.is_profanity
                })
                
                logger.log_moderation_result(
                    comment_data['text'], 
                    prepared_comment['is_moderated'],
                    moderation_result.moderation_reason
                )
                
                # Классификация
                classification_result = self.classifier.classify_comment(comment_data['text'])
                prepared_comment.update({
                    'comment_type': classification_result.comment_type.value,
                    'sentiment': classification_result.sentiment.value,
                    'type_confidence': classification_result.type_confidence,
                    'sentiment_confidence': classification_result.sentiment_confidence
                })
                
                logger.log_classification_result(
                    comment_data['text'],
                    classification_result.comment_type.value,
                    classification_result.sentiment.value
                )
                
                # Определение языка
                language_result = self.language_detector.detect_language(comment_data['text'])
                prepared_comment.update({
                    'language': language_result.language.value,
                    'language_confidence': language_result.confidence,
                    'russian_ratio': language_result.russian_ratio,
                    'kazakh_ratio': language_result.kazakh_ratio
                })
                
                # Генерация ответа
                response = self.response_generator.generate_response(
                    comment_data['text'],
                    classification_result.comment_type,
                    classification_result.sentiment,
                    language_result.language,
                    moderation_result.is_spam or moderation_result.is_toxic or moderation_result.is_profanity
                )
                prepared_comment['suggested_response'] = response
                
                logger.log_response_generation(comment_data['text'], response)
                
                processed_comments.append(prepared_comment)
                
            except Exception as e:
                logger.error(f"Ошибка обработки комментария: {e}")
                # Добавляем комментарий с минимальными данными
                comment_data['error'] = str(e)
                processed_comments.append(comment_data)
        
        return processed_comments
    
    def generate_report(self, processed_comments: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Генерирует сводный отчет
        
        Args:
            processed_comments: Список обработанных комментариев
            
        Returns:
            Словарь с отчетом
        """
        if not processed_comments:
            return {}
        
        total_comments = len(processed_comments)
        moderated_comments = sum(1 for c in processed_comments if c.get('is_moderated', False))
        
        # Статистика по типам
        type_stats = {}
        for comment in processed_comments:
            comment_type = comment.get('comment_type', 'unknown')
            type_stats[comment_type] = type_stats.get(comment_type, 0) + 1
        
        # Статистика по тональности
        sentiment_stats = {}
        for comment in processed_comments:
            sentiment = comment.get('sentiment', 'unknown')
            sentiment_stats[sentiment] = sentiment_stats.get(sentiment, 0) + 1
        
        # Статистика по языкам
        language_stats = {}
        for comment in processed_comments:
            language = comment.get('language', 'unknown')
            language_stats[language] = language_stats.get(language, 0) + 1
        
        # Статистика по платформам
        platform_stats = {}
        for comment in processed_comments:
            platform = comment.get('platform', 'unknown')
            platform_stats[platform] = platform_stats.get(platform, 0) + 1
        
        report = {
            'summary': {
                'total_comments': total_comments,
                'moderated_comments': moderated_comments,
                'moderation_rate': round(moderated_comments / total_comments * 100, 2) if total_comments > 0 else 0,
                'generated_at': datetime.now().isoformat()
            },
            'statistics': {
                'by_type': type_stats,
                'by_sentiment': sentiment_stats,
                'by_language': language_stats,
                'by_platform': platform_stats
            },
            'comments': processed_comments
        }
        
        return report
    
    def export_results(self, report: Dict[str, Any], format_type: str = 'excel') -> bool:
        """
        Экспортирует результаты в файл
        
        Args:
            report: Отчет с результатами
            format_type: Тип формата ('csv', 'excel', 'json')
            
        Returns:
            True если экспорт успешен, False иначе
        """
        filename = self.exporter.get_export_filename(format_type=format_type)
        
        success = self.exporter.export_report(
            report['comments'], 
            filename, 
            format_type
        )
        
        if success:
            logger.log_export_result(filename, len(report['comments']))
            print(f"Результаты экспортированы в файл: {filename}")
        
        return success
    
    def run_analysis(self, url: str, export_format: str = 'excel') -> Dict[str, Any]:
        """
        Запускает полный анализ URL
        
        Args:
            url: URL для анализа
            export_format: Формат экспорта
            
        Returns:
            Отчет с результатами
        """
        start_time = time.time()
        
        logger.info(f"Начинаем анализ URL: {url}")
        
        # Парсинг
        comments_data = self.parse_url(url)
        if not comments_data:
            logger.error("Не удалось получить комментарии")
            return {}
        
        # Обработка
        processed_comments = self.process_comments(comments_data)
        
        # Генерация отчета
        report = self.generate_report(processed_comments)
        
        # Экспорт
        self.export_results(report, export_format)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        logger.info(f"Анализ завершен за {processing_time:.2f} секунд")
        
        # Выводим краткую статистику
        self._print_summary(report)
        
        return report
    
    def _print_summary(self, report: Dict[str, Any]):
        """Выводит краткую сводку результатов"""
        if not report:
            print("Нет данных для отображения")
            return
        
        summary = report.get('summary', {})
        stats = report.get('statistics', {})
        
        print("\n" + "="*50)
        print("СВОДКА АНАЛИЗА")
        print("="*50)
        print(f"Общее количество комментариев: {summary.get('total_comments', 0)}")
        print(f"Замодерированные комментарии: {summary.get('moderated_comments', 0)}")
        print(f"Процент модерации: {summary.get('moderation_rate', 0)}%")
        
        print("\nСтатистика по типам:")
        for comment_type, count in stats.get('by_type', {}).items():
            print(f"  {comment_type}: {count}")
        
        print("\nСтатистика по тональности:")
        for sentiment, count in stats.get('by_sentiment', {}).items():
            print(f"  {sentiment}: {count}")
        
        print("\nСтатистика по языкам:")
        for language, count in stats.get('by_language', {}).items():
            print(f"  {language}: {count}")
        
        print("="*50)

def main():
    """Основная функция"""
    parser = argparse.ArgumentParser(description='AI-бот для модерации социальных сетей')
    parser.add_argument('--url', required=True, help='URL страницы/поста для анализа')
    parser.add_argument('--format', choices=['csv', 'excel', 'json'], default='excel',
                       help='Формат экспорта результатов')
    parser.add_argument('--verbose', action='store_true', help='Подробный вывод')
    
    args = parser.parse_args()
    
    # Настройка уровня логирования
    import logging
    if args.verbose:
        logger.logger.setLevel(logging.DEBUG)
    else:
        # По умолчанию показываем только WARNING и ERROR
        logger.logger.setLevel(logging.WARNING)
    
    # Создание и запуск бота
    bot = AIModerationBot()
    
    try:
        report = bot.run_analysis(args.url, args.format)
        
        if report:
            print("\nАнализ успешно завершен!")
        else:
            print("\nОшибка при выполнении анализа")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\nАнализ прерван пользователем")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        print(f"\nКритическая ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
