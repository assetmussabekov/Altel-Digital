"""
Модуль определения языка комментариев
"""
import re
from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class Language(Enum):
    """Поддерживаемые языки"""
    RUSSIAN = "ru"
    KAZAKH = "kk"
    MIXED = "mixed"
    UNKNOWN = "unknown"

@dataclass
class LanguageDetectionResult:
    """Результат определения языка"""
    language: Language
    confidence: float
    russian_ratio: float
    kazakh_ratio: float
    other_ratio: float

class LanguageDetector:
    """Класс для определения языка комментариев"""
    
    def __init__(self):
        self.russian_patterns = self._load_russian_patterns()
        self.kazakh_patterns = self._load_kazakh_patterns()
        self.cyrillic_pattern = re.compile(r'[а-яёәіңғүұқөһ]', re.IGNORECASE)
        self.latin_pattern = re.compile(r'[a-z]', re.IGNORECASE)
    
    def _load_russian_patterns(self) -> List[str]:
        """Загружает русские слова и паттерны"""
        return [
            'как', 'что', 'где', 'когда', 'почему', 'зачем',
            'хорошо', 'плохо', 'отлично', 'ужасно',
            'спасибо', 'пожалуйста', 'извините',
            'интернет', 'связь', 'тариф', 'услуга',
            'подключить', 'настроить', 'работать',
            'быстро', 'медленно', 'качественно',
            'рекомендую', 'советую', 'нравится',
            'проблема', 'ошибка', 'не работает',
            'обслуживание', 'поддержка', 'клиент'
        ]
    
    def _load_kazakh_patterns(self) -> List[str]:
        """Загружает казахские слова и паттерны"""
        return [
            # Вопросительные слова
            'қалай', 'не', 'қашан', 'қайда', 'неге', 'не үшін', 'қандай', 'қанша',
            # Прилагательные
            'жақсы', 'жаман', 'керемет', 'қорқынышты', 'өте жақсы', 'өте жаман',
            # Вежливые слова
            'рахмет', 'кешіріңіз', 'өтінемін', 'алғыс', 'білдіремін',
            # Технические термины
            'интернет', 'байланыс', 'тариф', 'қызмет', 'қызмет көрсету',
            # Действия
            'қосу', 'баптау', 'жұмыс істеу', 'жұмыс істемейді', 'алынады', 'қосуға',
            # Качество
            'жылдам', 'баяу', 'сапалы', 'қанағатсыз',
            # Рекомендации
            'ұсынамын', 'ұсынбаймын', 'кеңес беремін', 'ұнайды',
            # Проблемы
            'мәселе', 'қате', 'ыңғайсыздық', 'жағдай',
            # Общие слова
            'қолдау', 'клиент', 'маман', 'біздің', 'сізбен', 'байланысады',
            # Телефонные услуги
            'қоңырау', 'хабарласу', 'белсендіру', 'активация'
        ]
    
    def detect_language(self, text: str) -> LanguageDetectionResult:
        """
        Определяет язык комментария
        
        Args:
            text: Текст комментария
            
        Returns:
            LanguageDetectionResult с результатами определения языка
        """
        text_lower = text.lower()
        
        # Подсчет кириллических и латинских символов
        cyrillic_count = len(self.cyrillic_pattern.findall(text))
        latin_count = len(self.latin_pattern.findall(text))
        total_letters = cyrillic_count + latin_count
        
        if total_letters == 0:
            return LanguageDetectionResult(
                language=Language.UNKNOWN,
                confidence=0.0,
                russian_ratio=0.0,
                kazakh_ratio=0.0,
                other_ratio=1.0
            )
        
        # Подсчет русских слов
        russian_matches = 0
        for pattern in self.russian_patterns:
            if re.search(r'\b' + re.escape(pattern) + r'\b', text_lower):
                russian_matches += 1
        
        # Подсчет казахских слов
        kazakh_matches = 0
        for pattern in self.kazakh_patterns:
            if re.search(r'\b' + re.escape(pattern) + r'\b', text_lower):
                kazakh_matches += 1
        
        # Вычисление соотношений
        total_words = len(text.split())
        russian_ratio = russian_matches / total_words if total_words > 0 else 0
        kazakh_ratio = kazakh_matches / total_words if total_words > 0 else 0
        other_ratio = 1 - russian_ratio - kazakh_ratio
        
        # Определение языка
        if russian_ratio > 0.3 and kazakh_ratio > 0.3:
            language = Language.MIXED
            confidence = min(russian_ratio + kazakh_ratio, 1.0)
        elif russian_ratio > kazakh_ratio and russian_ratio > 0.1:
            language = Language.RUSSIAN
            confidence = russian_ratio
        elif kazakh_ratio > russian_ratio and kazakh_ratio > 0.1:
            language = Language.KAZAKH
            confidence = kazakh_ratio
        elif cyrillic_count > latin_count:
            # Если больше кириллицы, но нет четких слов, считаем русским
            language = Language.RUSSIAN
            confidence = 0.3
        else:
            language = Language.UNKNOWN
            confidence = 0.1
        
        return LanguageDetectionResult(
            language=language,
            confidence=confidence,
            russian_ratio=russian_ratio,
            kazakh_ratio=kazakh_ratio,
            other_ratio=other_ratio
        )
    
    def is_cyrillic_text(self, text: str) -> bool:
        """Проверяет, содержит ли текст кириллические символы"""
        return bool(self.cyrillic_pattern.search(text))
    
    def extract_emojis(self, text: str) -> List[str]:
        """Извлекает эмодзи из текста"""
        emoji_pattern = re.compile(
            r'[\U0001F600-\U0001F64F]|'  # эмоции
            r'[\U0001F300-\U0001F5FF]|'  # символы и пиктограммы
            r'[\U0001F680-\U0001F6FF]|'  # транспорт
            r'[\U0001F1E0-\U0001F1FF]|'  # флаги
            r'[\U00002600-\U000026FF]|'  # различные символы
            r'[\U00002700-\U000027BF]'   # Dingbats
        )
        return emoji_pattern.findall(text)
    
    def clean_text(self, text: str) -> str:
        """Очищает текст от лишних символов"""
        # Удаляем множественные пробелы
        text = re.sub(r'\s+', ' ', text)
        # Удаляем лишние знаки препинания
        text = re.sub(r'[!]{2,}', '!', text)
        text = re.sub(r'[?]{2,}', '?', text)
        text = re.sub(r'[.]{2,}', '.', text)
        return text.strip()
    
    def batch_detect(self, texts: List[str]) -> List[LanguageDetectionResult]:
        """Определяет язык для списка текстов"""
        return [self.detect_language(text) for text in texts]
