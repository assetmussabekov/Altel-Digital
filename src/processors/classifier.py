"""
Модуль классификации комментариев
"""
import re
from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class CommentType(Enum):
    """Типы комментариев"""
    QUESTION = "question"
    REVIEW = "review"
    COMPLAINT = "complaint"
    THANKS = "thanks"
    OTHER = "other"

class SentimentType(Enum):
    """Типы тональности"""
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

@dataclass
class ClassificationResult:
    """Результат классификации комментария"""
    comment_type: CommentType
    sentiment: SentimentType
    type_confidence: float
    sentiment_confidence: float

class CommentClassifier:
    """Класс для классификации комментариев"""
    
    def __init__(self):
        self.question_patterns = self._load_question_patterns()
        self.review_patterns = self._load_review_patterns()
        self.complaint_patterns = self._load_complaint_patterns()
        self.thanks_patterns = self._load_thanks_patterns()
        
        self.positive_words = self._load_positive_words()
        self.negative_words = self._load_negative_words()
    
    def _load_question_patterns(self) -> List[str]:
        """Загружает паттерны для вопросов"""
        return [
            r'как\s+',
            r'когда\s+',
            r'где\s+',
            r'что\s+',
            r'почему\s+',
            r'зачем\s+',
            r'сколько\s+',
            r'можно\s+ли',
            r'есть\s+ли',
            r'\?',
            # Казахские вопросительные слова и паттерны
            r'қалай\s+',  # как
            r'қашан\s+',  # когда
            r'қайда\s+',  # где
            r'қандай\s+', # какой
            r'қанша\s+',  # сколько
            r'не\s+',     # что
            r'неге\s+',   # почему
            r'не\s+үшін', # зачем
            r'қалай\s+болады', # как делается
            r'қалай\s+алынады', # как получить
            r'қалай\s+қосуға', # как подключить
            r'қандай\s+тариф', # какой тариф
            r'қандай\s+қызмет', # какая услуга
            r'бар\s+ма', # есть ли
            r'болуы\s+мүмкін', # возможно ли
            r'қалай\s+жұмыс', # как работает
            r'қалай\s+алуға', # как получить
            r'қалай\s+істеу', # как сделать
            # Дополнительные русские паттерны для вопросов
            r'когда\s+будет', # когда будет
            r'когда\s+будет\s+следующий', # когда будет следующий
            r'когда\s+будет\s+новый', # когда будет новый
            r'когда\s+начнется', # когда начнется
            r'когда\s+закончится', # когда закончится
            r'когда\s+можно', # когда можно
            r'когда\s+будет\s+доступен', # когда будет доступен
            r'когда\s+будет\s+розыгрыш', # когда будет розыгрыш
            r'когда\s+будет\s+акция', # когда будет акция
            r'когда\s+будет\s+скидка', # когда будет скидка
            r'когда\s+будет\s+обновление', # когда будет обновление
        ]
    
    def _load_review_patterns(self) -> List[str]:
        """Загружает паттерны для отзывов"""
        return [
            r'отличн|хорош|замечательн',
            r'плох|ужасн|кошмарн',
            r'рекомендую|советую',
            r'не\s+советую|не\s+рекомендую',
            r'качество|сервис|обслуживание',
            r'скорость|быстро|медленно',
            r'цены|стоимость|дорого|дешево',
            r'жақсы|жаман',  # казахский
            r'ұсынамын|ұсынбаймын',
            # Дополнительные паттерны для положительных отзывов
            r'отличная\s+работа',
            r'хорошая\s+работа',
            r'замечательная\s+работа',
            r'отличный\s+сервис',
            r'хороший\s+сервис',
            r'отличное\s+обслуживание',
            r'хорошее\s+обслуживание',
            r'команда\s+поддержки',
            r'поддержка\s+работает',
            r'быстрая\s+помощь',
            r'качественная\s+работа',
            r'профессиональная\s+работа',
            r'доволен\s+работой',
            r'довольна\s+работой'
        ]
    
    def _load_complaint_patterns(self) -> List[str]:
        """Загружает паттерны для жалоб"""
        return [
            r'жалуюсь|жалоба',
            r'проблема|проблемы',
            r'не\s+работает|не\s+работаю',
            r'сломан|сломана|сломано',
            r'ошибка|ошибки',
            r'не\s+подключается',
            r'медленно|медленный',
            r'дорого|дорогой',
            r'плохое\s+обслуживание',
            r'не\s+помогают',
            r'шағымданамын',  # казахский
            r'мәселе|проблема',
            r'жұмыс\s+істемейді'
        ]
    
    def _load_thanks_patterns(self) -> List[str]:
        """Загружает паттерны для благодарностей"""
        return [
            r'спасибо|благодарю',
            r'спасибо\s+большое',
            r'очень\s+благодарен',
            r'рахмет|рахмет\s+сізге',  # казахский
            r'көп\s+рахмет',
            r'алғыс\s+білдіремін'
        ]
    
    def _load_positive_words(self) -> List[str]:
        """Загружает позитивные слова"""
        return [
            'отлично', 'отличная', 'отличный', 'отличное', 'хорошо', 'хорошая', 'хороший', 'хорошее',
            'замечательно', 'замечательная', 'замечательный', 'замечательное', 'прекрасно',
            'супер', 'классно', 'здорово', 'великолепно',
            'быстро', 'быстрая', 'быстрый', 'качественно', 'качественная', 'качественный',
            'удобно', 'удобная', 'удобный', 'понравилось', 'понравилась', 'понравился',
            'рекомендую', 'советую', 'доволен', 'довольна', 'довольны',
            'профессиональная', 'профессиональный', 'профессиональное',
            'команда', 'поддержка', 'поддержки', 'работа', 'работы', 'сервис',
            'жақсы', 'керемет', 'тамаша', 'өте жақсы'  # казахский
        ]
    
    def _load_negative_words(self) -> List[str]:
        """Загружает негативные слова"""
        return [
            'плохо', 'ужасно', 'кошмарно', 'отвратительно',
            'медленно', 'неудобно', 'некачественно', 'разочарован',
            'не советую', 'не рекомендую', 'недоволен', 'недовольна',
            'жаман', 'қорқынышты', 'жағымсыз', 'қанағатсыз'  # казахский
        ]
    
    def classify_comment(self, text: str) -> ClassificationResult:
        """
        Классифицирует комментарий по типу и тональности
        
        Args:
            text: Текст комментария
            
        Returns:
            ClassificationResult с результатами классификации
        """
        text_lower = text.lower()
        
        # Определение типа комментария
        comment_type, type_confidence = self._classify_type(text_lower)
        
        # Определение тональности
        sentiment, sentiment_confidence = self._classify_sentiment(text_lower)
        
        return ClassificationResult(
            comment_type=comment_type,
            sentiment=sentiment,
            type_confidence=type_confidence,
            sentiment_confidence=sentiment_confidence
        )
    
    def _classify_type(self, text: str) -> Tuple[CommentType, float]:
        """Определяет тип комментария"""
        scores = {
            CommentType.QUESTION: self._calculate_question_score(text),
            CommentType.REVIEW: self._calculate_review_score(text),
            CommentType.COMPLAINT: self._calculate_complaint_score(text),
            CommentType.THANKS: self._calculate_thanks_score(text)
        }
        
        # Специальная логика для смешанных комментариев (отзыв + вопрос)
        # Если есть вопросительный знак или вопросительные слова, приоритет у вопроса
        question_indicators = [
            r'\?', r'когда\s+будет', r'когда\s+можно', r'когда\s+начнется',
            r'когда\s+закончится', r'когда\s+будет\s+следующий', r'когда\s+будет\s+новый',
            r'когда\s+будет\s+новая', r'когда\s+будет\s+акция', r'когда\s+будет\s+скидка',
            r'когда\s+будет\s+новая\s+акция', r'когда\s+будет\s+новая\s+скидка'
        ]
        
        has_question_indicator = any(re.search(pattern, text, re.IGNORECASE) for pattern in question_indicators)
        
        if has_question_indicator and scores[CommentType.QUESTION] > 0.1:
            # Если есть явные признаки вопроса, приоритет у вопроса
            return CommentType.QUESTION, max(scores[CommentType.QUESTION], 0.7)
        
        # Находим тип с максимальным счетом
        best_type = max(scores, key=scores.get)
        max_score = scores[best_type]
        
        # Если максимальный счет слишком низкий, считаем "другим"
        if max_score < 0.3:
            return CommentType.OTHER, 0.5
        
        return best_type, max_score
    
    def _calculate_question_score(self, text: str) -> float:
        """Вычисляет оценку для типа "вопрос" """
        matches = 0
        for pattern in self.question_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        # Увеличиваем вес для казахских вопросов
        kazakh_question_patterns = [
            r'қандай\s+тариф', r'қалай\s+алынады', r'қалай\s+қосуға', 
            r'қалай\s+болады', r'қалай\s+жұмыс', r'қалай\s+алуға',
            r'қалай\s+интернет', r'қалай\s+қосуға\s+болады'
        ]
        
        kazakh_matches = 0
        for pattern in kazakh_question_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                kazakh_matches += 1
        
        # Специальные проверки для русских вопросов с "когда"
        russian_question_patterns = [
            r'когда\s+будет\s+следующий', r'когда\s+будет\s+новый',
            r'когда\s+будет\s+розыгрыш', r'когда\s+будет\s+акция',
            r'когда\s+будет\s+скидка', r'когда\s+будет\s+доступен'
        ]
        
        russian_matches = 0
        for pattern in russian_question_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                russian_matches += 1
        
        base_score = min(matches / len(self.question_patterns) * 2, 1.0)
        kazakh_bonus = kazakh_matches * 0.3  # Бонус за казахские вопросы
        russian_bonus = russian_matches * 0.4  # Бонус за русские вопросы с "когда"
        
        return min(base_score + kazakh_bonus + russian_bonus, 1.0)
    
    def _calculate_review_score(self, text: str) -> float:
        """Вычисляет оценку для типа "отзыв" """
        matches = 0
        for pattern in self.review_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        # Улучшенная логика: если найден хотя бы один паттерн отзыва, это уже подозрительно
        if matches > 0:
            base_score = min(0.3 + (matches * 0.4), 1.0)  # Минимум 0.3 за один паттерн
        else:
            base_score = 0.0
        
        # Дополнительные проверки для положительных отзывов
        positive_phrases = [
            r'отличная\s+работа',
            r'хорошая\s+работа', 
            r'команда\s+поддержки',
            r'быстрая\s+помощь',
            r'качественная\s+работа',
            r'профессиональная\s+работа'
        ]
        
        for phrase in positive_phrases:
            if re.search(phrase, text, re.IGNORECASE):
                base_score = max(base_score, 0.7)  # Высокий счет для положительных отзывов
                break
        
        return min(base_score, 1.0)
    
    def _calculate_complaint_score(self, text: str) -> float:
        """Вычисляет оценку для типа "жалоба" """
        matches = 0
        for pattern in self.complaint_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        return min(matches / len(self.complaint_patterns) * 2, 1.0)
    
    def _calculate_thanks_score(self, text: str) -> float:
        """Вычисляет оценку для типа "благодарность" """
        matches = 0
        for pattern in self.thanks_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        return min(matches / len(self.thanks_patterns) * 2, 1.0)
    
    def _classify_sentiment(self, text: str) -> Tuple[SentimentType, float]:
        """Определяет тональность комментария"""
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.positive_words if word in text_lower)
        negative_count = sum(1 for word in self.negative_words if word in text_lower)
        
        total_words = len(text.split())
        if total_words == 0:
            return SentimentType.NEUTRAL, 0.5
        
        positive_ratio = positive_count / total_words
        negative_ratio = negative_count / total_words
        
        # Специальные проверки для положительных фраз
        positive_phrases = [
            'отличная работа', 'хорошая работа', 'замечательная работа',
            'отличный сервис', 'хороший сервис', 'отличное обслуживание',
            'хорошее обслуживание', 'команда поддержки', 'быстрая помощь',
            'качественная работа', 'профессиональная работа'
        ]
        
        for phrase in positive_phrases:
            if phrase in text_lower:
                return SentimentType.POSITIVE, 0.8
        
        # Специальные проверки для отрицательных фраз
        negative_phrases = [
            'плохая работа', 'ужасная работа', 'плохое обслуживание',
            'ужасное обслуживание', 'плохой сервис', 'ужасный сервис',
            'не работает', 'не помогает', 'медленно работает',
            'плохо работает', 'плохое качество', 'ужасное качество',
            'плохо работает интернет', 'плохое покрытие', 'ужасное покрытие',
            'не работает интернет', 'медленный интернет', 'плохая связь',
            'ужасная связь', 'плохой сигнал', 'нет связи'
        ]
        
        for phrase in negative_phrases:
            if phrase in text_lower:
                return SentimentType.NEGATIVE, 0.8
        
        if positive_ratio > negative_ratio and positive_ratio > 0.1:
            return SentimentType.POSITIVE, positive_ratio
        elif negative_ratio > positive_ratio and negative_ratio > 0.1:
            return SentimentType.NEGATIVE, negative_ratio
        else:
            return SentimentType.NEUTRAL, 0.5
    
    def batch_classify(self, comments: List[str]) -> List[ClassificationResult]:
        """Классифицирует список комментариев"""
        return [self.classify_comment(comment) for comment in comments]
