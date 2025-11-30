"""
Модуль обработки данных
"""
import re
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from dataclasses import asdict

class DataHandler:
    """Класс для обработки и очистки данных"""
    
    def __init__(self):
        self.emoji_pattern = re.compile(
            r'[\U0001F600-\U0001F64F]|'  # эмоции
            r'[\U0001F300-\U0001F5FF]|'  # символы и пиктограммы
            r'[\U0001F680-\U0001F6FF]|'  # транспорт
            r'[\U0001F1E0-\U0001F1FF]|'  # флаги
            r'[\U00002600-\U000026FF]|'  # различные символы
            r'[\U00002700-\U000027BF]'   # Dingbats
        )
    
    def clean_text(self, text: str) -> str:
        """
        Очищает текст от лишних символов и форматирования
        
        Args:
            text: Исходный текст
            
        Returns:
            Очищенный текст
        """
        if not text:
            return ""
        
        # Удаляем HTML теги
        text = re.sub(r'<[^>]+>', '', text)
        
        # Удаляем множественные пробелы
        text = re.sub(r'\s+', ' ', text)
        
        # Удаляем множественные знаки препинания
        text = re.sub(r'[!]{2,}', '!', text)
        text = re.sub(r'[?]{2,}', '?', text)
        text = re.sub(r'[.]{2,}', '.', text)
        
        # Удаляем лишние символы
        text = re.sub(r'[^\w\s\.,!?;:()\-]', '', text)
        
        return text.strip()
    
    def extract_emojis(self, text: str) -> List[str]:
        """
        Извлекает эмодзи из текста
        
        Args:
            text: Исходный текст
            
        Returns:
            Список найденных эмодзи
        """
        return self.emoji_pattern.findall(text)
    
    def remove_emojis(self, text: str) -> str:
        """
        Удаляет эмодзи из текста
        
        Args:
            text: Исходный текст
            
        Returns:
            Текст без эмодзи
        """
        return self.emoji_pattern.sub('', text)
    
    def normalize_text(self, text: str) -> str:
        """
        Нормализует текст для анализа
        
        Args:
            text: Исходный текст
            
        Returns:
            Нормализованный текст
        """
        # Приводим к нижнему регистру
        text = text.lower()
        
        # Удаляем эмодзи
        text = self.remove_emojis(text)
        
        # Очищаем от лишних символов
        text = self.clean_text(text)
        
        return text
    
    def validate_comment_data(self, comment_data: Dict[str, Any]) -> bool:
        """
        Проверяет корректность данных комментария
        
        Args:
            comment_data: Данные комментария
            
        Returns:
            True если данные корректны, False иначе
        """
        required_fields = ['text', 'author', 'timestamp']
        
        for field in required_fields:
            if field not in comment_data or not comment_data[field]:
                return False
        
        # Проверяем длину текста
        if len(comment_data['text']) < 1 or len(comment_data['text']) > 1000:
            return False
        
        return True
    
    def prepare_comment_for_analysis(self, comment_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Подготавливает данные комментария для анализа
        
        Args:
            comment_data: Исходные данные комментария
            
        Returns:
            Подготовленные данные
        """
        prepared_data = comment_data.copy()
        
        # Нормализуем текст
        prepared_data['normalized_text'] = self.normalize_text(comment_data['text'])
        
        # Извлекаем эмодзи
        prepared_data['emojis'] = self.extract_emojis(comment_data['text'])
        
        # Добавляем метаданные
        prepared_data['text_length'] = len(comment_data['text'])
        prepared_data['word_count'] = len(comment_data['text'].split())
        
        return prepared_data
    
    def batch_prepare_comments(self, comments_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Подготавливает список комментариев для анализа
        
        Args:
            comments_data: Список данных комментариев
            
        Returns:
            Список подготовленных данных
        """
        prepared_comments = []
        
        for comment_data in comments_data:
            if self.validate_comment_data(comment_data):
                prepared_comment = self.prepare_comment_for_analysis(comment_data)
                prepared_comments.append(prepared_comment)
        
        return prepared_comments
    
    def save_to_json(self, data: List[Dict[str, Any]], filename: str):
        """
        Сохраняет данные в JSON файл
        
        Args:
            data: Данные для сохранения
            filename: Имя файла
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2, default=str)
        except Exception as e:
            print(f"Ошибка сохранения в JSON: {e}")
    
    def load_from_json(self, filename: str) -> List[Dict[str, Any]]:
        """
        Загружает данные из JSON файла
        
        Args:
            filename: Имя файла
            
        Returns:
            Загруженные данные
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Ошибка загрузки из JSON: {e}")
            return []
    
    def convert_dataclass_to_dict(self, obj) -> Dict[str, Any]:
        """
        Конвертирует dataclass объект в словарь
        
        Args:
            obj: Dataclass объект
            
        Returns:
            Словарь с данными
        """
        return asdict(obj)
    
    def filter_comments_by_criteria(self, comments: List[Dict[str, Any]], 
                                  criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Фильтрует комментарии по критериям
        
        Args:
            comments: Список комментариев
            criteria: Критерии фильтрации
            
        Returns:
            Отфильтрованный список
        """
        filtered_comments = []
        
        for comment in comments:
            match = True
            
            for key, value in criteria.items():
                if key in comment:
                    if isinstance(value, list):
                        if comment[key] not in value:
                            match = False
                            break
                    else:
                        if comment[key] != value:
                            match = False
                            break
                else:
                    match = False
                    break
            
            if match:
                filtered_comments.append(comment)
        
        return filtered_comments
