"""
Модуль экспорта данных в различные форматы
"""
import pandas as pd
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

class DataExporter:
    """Класс для экспорта данных в различные форматы"""
    
    def __init__(self):
        self.supported_formats = ['csv', 'excel', 'json']
    
    def export_to_csv(self, data: List[Dict[str, Any]], filename: str) -> bool:
        """
        Экспортирует данные в CSV файл
        
        Args:
            data: Данные для экспорта
            filename: Имя файла
            
        Returns:
            True если экспорт успешен, False иначе
        """
        try:
            df = pd.DataFrame(data)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            return True
        except Exception as e:
            print(f"Ошибка экспорта в CSV: {e}")
            return False
    
    def export_to_excel(self, data: List[Dict[str, Any]], filename: str) -> bool:
        """
        Экспортирует данные в Excel файл
        
        Args:
            data: Данные для экспорта
            filename: Имя файла
            
        Returns:
            True если экспорт успешен, False иначе
        """
        try:
            df = pd.DataFrame(data)
            
            # Создаем Excel файл с несколькими листами
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Основные данные
                df.to_excel(writer, sheet_name='Комментарии', index=False)
                
                # Статистика
                stats_df = self._create_statistics_df(data)
                stats_df.to_excel(writer, sheet_name='Статистика', index=False)
                
                # Сводка
                summary_df = self._create_summary_df(data)
                summary_df.to_excel(writer, sheet_name='Сводка', index=False)
            
            return True
        except Exception as e:
            print(f"Ошибка экспорта в Excel: {e}")
            return False
    
    def export_to_json(self, data: List[Dict[str, Any]], filename: str) -> bool:
        """
        Экспортирует данные в JSON файл
        
        Args:
            data: Данные для экспорта
            filename: Имя файла
            
        Returns:
            True если экспорт успешен, False иначе
        """
        try:
            export_data = {
                'export_info': {
                    'timestamp': datetime.now().isoformat(),
                    'total_records': len(data),
                    'format': 'json'
                },
                'data': data
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, ensure_ascii=False, indent=2, default=str)
            
            return True
        except Exception as e:
            print(f"Ошибка экспорта в JSON: {e}")
            return False
    
    def _create_statistics_df(self, data: List[Dict[str, Any]]) -> pd.DataFrame:
        """Создает DataFrame со статистикой"""
        if not data:
            return pd.DataFrame()
        
        stats = []
        
        # Статистика по платформам
        platforms = {}
        for item in data:
            platform = item.get('platform', 'unknown')
            platforms[platform] = platforms.get(platform, 0) + 1
        
        for platform, count in platforms.items():
            stats.append({
                'Метрика': 'Платформа',
                'Значение': platform,
                'Количество': count,
                'Процент': round(count / len(data) * 100, 2)
            })
        
        # Статистика по типам комментариев
        comment_types = {}
        for item in data:
            comment_type = item.get('comment_type', 'unknown')
            comment_types[comment_type] = comment_types.get(comment_type, 0) + 1
        
        for comment_type, count in comment_types.items():
            stats.append({
                'Метрика': 'Тип комментария',
                'Значение': comment_type,
                'Количество': count,
                'Процент': round(count / len(data) * 100, 2)
            })
        
        # Статистика по тональности
        sentiments = {}
        for item in data:
            sentiment = item.get('sentiment', 'unknown')
            sentiments[sentiment] = sentiments.get(sentiment, 0) + 1
        
        for sentiment, count in sentiments.items():
            stats.append({
                'Метрика': 'Тональность',
                'Значение': sentiment,
                'Количество': count,
                'Процент': round(count / len(data) * 100, 2)
            })
        
        # Статистика по языкам
        languages = {}
        for item in data:
            language = item.get('language', 'unknown')
            languages[language] = languages.get(language, 0) + 1
        
        for language, count in languages.items():
            stats.append({
                'Метрика': 'Язык',
                'Значение': language,
                'Количество': count,
                'Процент': round(count / len(data) * 100, 2)
            })
        
        return pd.DataFrame(stats)
    
    def _create_summary_df(self, data: List[Dict[str, Any]]) -> pd.DataFrame:
        """Создает DataFrame со сводкой"""
        if not data:
            return pd.DataFrame()
        
        summary = []
        
        # Общая статистика
        total_comments = len(data)
        moderated_comments = sum(1 for item in data if item.get('is_moderated', False))
        questions = sum(1 for item in data if item.get('comment_type') == 'question')
        complaints = sum(1 for item in data if item.get('comment_type') == 'complaint')
        positive_sentiment = sum(1 for item in data if item.get('sentiment') == 'positive')
        negative_sentiment = sum(1 for item in data if item.get('sentiment') == 'negative')
        
        summary.extend([
            {'Показатель': 'Общее количество комментариев', 'Значение': total_comments},
            {'Показатель': 'Замодерированные комментарии', 'Значение': moderated_comments},
            {'Показатель': 'Процент модерации', 'Значение': f"{round(moderated_comments / total_comments * 100, 2)}%"},
            {'Показатель': 'Вопросы', 'Значение': questions},
            {'Показатель': 'Жалобы', 'Значение': complaints},
            {'Показатель': 'Позитивные комментарии', 'Значение': positive_sentiment},
            {'Показатель': 'Негативные комментарии', 'Значение': negative_sentiment},
            {'Показатель': 'Дата экспорта', 'Значение': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ])
        
        return pd.DataFrame(summary)
    
    def export_report(self, data: List[Dict[str, Any]], filename: str, 
                     format_type: str = 'excel') -> bool:
        """
        Экспортирует полный отчет
        
        Args:
            data: Данные для экспорта
            filename: Имя файла
            format_type: Тип формата ('csv', 'excel', 'json')
            
        Returns:
            True если экспорт успешен, False иначе
        """
        if format_type not in self.supported_formats:
            print(f"Неподдерживаемый формат: {format_type}")
            return False
        
        # Создаем директорию для экспорта если её нет
        export_dir = "exports"
        if not os.path.exists(export_dir):
            os.makedirs(export_dir)
        
        full_filename = os.path.join(export_dir, filename)
        
        if format_type == 'csv':
            return self.export_to_csv(data, full_filename)
        elif format_type == 'excel':
            return self.export_to_excel(data, full_filename)
        elif format_type == 'json':
            return self.export_to_json(data, full_filename)
        
        return False
    
    def get_export_filename(self, prefix: str = "moderation_report", 
                          format_type: str = 'excel') -> str:
        """
        Генерирует имя файла для экспорта
        
        Args:
            prefix: Префикс имени файла
            format_type: Тип формата
            
        Returns:
            Имя файла
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        extension = format_type if format_type != 'excel' else 'xlsx'
        return f"{prefix}_{timestamp}.{extension}"
