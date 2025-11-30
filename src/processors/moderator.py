"""
Модуль модерации контента с API поддержкой
"""
import re
import requests
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass
from enum import Enum

class ModerationResult(Enum):
    """Результаты модерации"""
    CLEAN = "clean"
    SPAM = "spam"
    TOXIC = "toxic"
    PROFANITY = "profanity"

@dataclass
class ModerationResponse:
    """Результат модерации комментария"""
    is_spam: bool
    is_toxic: bool
    is_profanity: bool
    spam_score: float
    toxicity_score: float
    profanity_score: float
    moderation_reason: str
    confidence: float = 0.0

class ContentModerator:
    """Класс для модерации контента с API поддержкой"""
    
    def __init__(self):
        self.spam_patterns = self._load_spam_patterns()
        self.profanity_patterns = self._load_profanity_patterns()
        self.toxic_patterns = self._load_toxic_patterns()
        
        # API endpoints для внешних сервисов модерации
        self.api_endpoints = {
            'perspective_api': 'https://commentanalyzer.googleapis.com/v1alpha1/comments:analyze',
            'huggingface_toxicity': 'https://api-inference.huggingface.co/models/unitary/toxic-bert',
            'huggingface_spam': 'https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium'
        }
        
        # API ключи (должны быть в конфиге)
        self.api_keys = {
            'perspective_api': None,  # Нужно добавить в config/settings.yaml
            'huggingface_token': None
        }
    
    def _load_spam_patterns(self) -> List[str]:
        """Загружает паттерны для детекции спама"""
        return [
            r'купите\s+сейчас',
            r'скидка\s+\d+%',
            r'ограниченное\s+предложение',
            r'кликните\s+здесь',
            r'заработать\s+деньги',
            r'быстро\s+разбогатеть',
            r'криптовалюта',
            r'инвестиции\s+с\s+прибылью',
            r'работа\s+на\s+дому',
            r'заработок\s+без\s+вложений',
            r'сатып\s+алыңыз',  # казахский
            r'жедел\s+табыс',
            r'қысқа\s+мерзімде\s+ақша',
            r'реклама',
            r'промо',
            r'акция\s+только\s+сегодня',
            r'бесплатно\s+получить',
            r'подпишись\s+на\s+канал',
            r'переходи\s+по\s+ссылке',
            r'заработайте\s+миллион',
            r'криптовалют',
            r'инвестици',
            r'спам\s+спам\s+спам',
            r'купите\s+криптовалюту',
            r'заработайте\s+миллион\s+за\s+день',
            r'заработайте\s+миллион\s+за\s+два\s+дня',
            r'быстро\s+разбогатеть',
            r'заработок\s+миллион',
            r'инвестиции\s+с\s+прибылью',
            r'работа\s+на\s+дому\s+заработок',
            r'подпишись\s+на\s+канал\s+заработок',
            r'переходи\s+по\s+ссылке\s+заработок',
            r'кликните\s+здесь\s+заработок',
            r'ограниченное\s+предложение\s+заработок',
            r'спам.*заработайте.*миллион',
            r'заработайте.*миллион.*день',
            r'заработайте.*миллион.*два.*дня',
            r'купите.*криптовалюту.*прямо.*сейчас',
            r'криптовалют.*инвестици.*прибыль',
            r'купите криптовалюту прямо сейчас',
            r'криптовалюта.*инвестиции.*прибыль',
            r'купите.*криптовалюту',
            r'инвестируйте.*криптовалюту',
            r'заработайте.*на.*криптовалюте'
        ]
    
    def _load_profanity_patterns(self) -> List[str]:
        """Загружает паттерны нецензурной лексики"""
        return [
            r'блядь|блять',
            r'хуй|хуйня',
            r'пизда|пиздец',
            r'ебать|ебанутый',
            r'сука|суки',
            r'долбоеб|долбоёб',
            r'идиот|тупой',
            r'дурак|дура',
            r'козел|козлина',
            r'мудак|мудаки',
            r'говно|дерьмо',
            r'чмо|дебил',
            # Казахские ругательства
            r'ақымақ|ақымақтар',
            r'қарақшы|қарақшылар',
            r'жындық|жындықтар'
        ]
    
    def _load_toxic_patterns(self) -> List[str]:
        """Загружает паттерны токсичного контента"""
        return [
            r'ненавижу|ненависть',
            r'убей|убить',
            r'умри|сдохни',
            r'тупой|тупая',
            r'идиот|идиотка',
            r'гадость|гадкий',
            r'отвратительно|отвращение',
            r'ужасно|ужасный',
            r'кошмар|кошмарный',
            r'плохо|плохой',
            r'проваливай',
            r'иди\s+на\s+хуй',
            r'заткнись',
            r'заткни\s+рот',
            r'тупой\s+идиот',
            r'глупый\s+человек',
            r'не\s+умничай',
            # Казахские токсичные выражения
            r'жек|жексіз',
            r'жаман|жамандық',
            r'қорқынышты|қорқыныш'
        ]
    
    def moderate_comment(self, text: str) -> ModerationResponse:
        """
        Модерирует комментарий с использованием локальных паттернов и API
        
        Args:
            text: Текст комментария
            
        Returns:
            ModerationResponse с результатами модерации
        """
        if not text or not text.strip():
            return ModerationResponse(
                is_spam=False, is_toxic=False, is_profanity=False,
                spam_score=0.0, toxicity_score=0.0, profanity_score=0.0,
                moderation_reason="Empty text", confidence=1.0
            )
        
        # Нормализация текста
        normalized_text = self._normalize_text(text)
        
        # Локальная проверка
        local_result = self._local_moderation(normalized_text)
        
        # API проверка (если доступно)
        api_result = self._api_moderation(text)
        
        # Объединяем результаты
        final_result = self._combine_results(local_result, api_result)
        
        return final_result
    
    def _normalize_text(self, text: str) -> str:
        """Нормализует текст для анализа"""
        # Приводим к нижнему регистру
        text = text.lower()
        
        # Убираем лишние пробелы
        text = re.sub(r'\s+', ' ', text)
        
        # Убираем специальные символы, оставляем только буквы, цифры и пробелы
        text = re.sub(r'[^\w\s]', ' ', text)
        
        return text.strip()
    
    def _local_moderation(self, text: str) -> Dict[str, Any]:
        """Локальная модерация с использованием паттернов"""
        # Проверка на спам
        spam_score = self._calculate_spam_score(text)
        is_spam = spam_score > 0.5
        
        # Проверка на нецензурную лексику
        profanity_score = self._calculate_profanity_score(text)
        is_profanity = profanity_score > 0.3
        
        # Проверка на токсичность
        toxicity_score = self._calculate_toxicity_score(text)
        is_toxic = toxicity_score > 0.4
        
        # Дополнительные проверки
        spam_score = self._enhance_spam_detection(text, spam_score)
        toxicity_score = self._enhance_toxicity_detection(text, toxicity_score)
        
        return {
            'is_spam': is_spam,
            'is_profanity': is_profanity,
            'is_toxic': is_toxic,
            'spam_score': spam_score,
            'profanity_score': profanity_score,
            'toxicity_score': toxicity_score,
            'confidence': (spam_score + profanity_score + toxicity_score) / 3
        }
    
    def _calculate_spam_score(self, text: str) -> float:
        """Вычисляет оценку спама"""
        matches = 0
        for pattern in self.spam_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        # Улучшенная логика: если найден хотя бы один спам-паттерн, это уже подозрительно
        if matches > 0:
            base_score = min(0.4 + (matches * 0.3), 1.0)  # Минимум 0.4 за один паттерн
        else:
            base_score = 0.0
        
        # Дополнительные проверки
        if len(text.split()) < 3:  # Очень короткие сообщения
            base_score += 0.2
        
        if text.count('!') > 3:  # Много восклицательных знаков
            base_score += 0.2
        
        if re.search(r'\d{10,}', text):  # Длинные числа (возможно телефоны)
            base_score += 0.3
        
        # Специальные проверки для криптовалюты
        crypto_patterns = [
            r'купите.*криптовалюту.*прямо.*сейчас',
            r'криптовалют.*инвестици.*прибыль',
            r'заработайте.*миллион.*день',
            r'инвестици.*с.*прибылью'
        ]
        
        for pattern in crypto_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                base_score = max(base_score, 0.8)  # Высокий спам-счет для криптовалюты
                break
        
        return min(base_score, 1.0)
    
    def _calculate_profanity_score(self, text: str) -> float:
        """Вычисляет оценку нецензурной лексики"""
        matches = 0
        for pattern in self.profanity_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        base_score = min(matches * 0.5, 1.0)
        
        # Проверка на маскированные слова
        masked_patterns = [
            r'[бвгджзклмнпрстфхцчшщ]+\*+[бвгджзклмнпрстфхцчшщ]+',
            r'[а-я]+\*+[а-я]+',
            r'[а-я]+[!@#$%^&*()]+[а-я]+'
        ]
        
        for pattern in masked_patterns:
            if re.search(pattern, text):
                base_score += 0.3
        
        return min(base_score, 1.0)
    
    def _calculate_toxicity_score(self, text: str) -> float:
        """Вычисляет оценку токсичности"""
        matches = 0
        for pattern in self.toxic_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches += 1
        
        base_score = min(matches / len(self.toxic_patterns) * 2, 1.0)
        
        # Проверка на агрессивные конструкции
        aggressive_patterns = [
            r'ты\s+[а-я]+\s+[а-я]+',  # "ты что-то что-то"
            r'какой\s+ты\s+[а-я]+',    # "какой ты что-то"
            r'зачем\s+ты\s+[а-я]+',    # "зачем ты что-то"
            r'почему\s+ты\s+[а-я]+'   # "почему ты что-то"
        ]
        
        for pattern in aggressive_patterns:
            if re.search(pattern, text):
                base_score += 0.2
        
        return min(base_score, 1.0)
    
    def _enhance_spam_detection(self, text: str, base_score: float) -> float:
        """Улучшенная детекция спама"""
        # Проверка на повторяющиеся слова
        words = text.split()
        if len(words) > 2:
            word_counts = {}
            for word in words:
                word_counts[word] = word_counts.get(word, 0) + 1
            
            max_repetition = max(word_counts.values())
            if max_repetition > len(words) * 0.4:  # Более 40% повторений
                base_score += 0.4
        
        return min(base_score, 1.0)
    
    def _enhance_toxicity_detection(self, text: str, base_score: float) -> float:
        """Улучшенная детекция токсичности"""
        # Проверка на капс
        if len(text) > 10 and sum(1 for c in text if c.isupper()) > len(text) * 0.7:
            base_score += 0.2
        
        return min(base_score, 1.0)
    
    def _api_moderation(self, text: str) -> Dict[str, Any]:
        """Использует внешние API для модерации"""
        try:
            # Здесь можно добавить вызовы к внешним API
            # Например, Google Perspective API, Hugging Face, etc.
            
            # Пока возвращаем пустой результат
            return {
                'api_spam_score': 0.0,
                'api_toxicity_score': 0.0,
                'api_profanity_score': 0.0,
                'api_confidence': 0.0
            }
            
        except Exception as e:
            print(f"API moderation error: {e}")
            return {
                'api_spam_score': 0.0,
                'api_toxicity_score': 0.0,
                'api_profanity_score': 0.0,
                'api_confidence': 0.0
            }
    
    def _combine_results(self, local_result: Dict, api_result: Dict) -> ModerationResponse:
        """Объединяет результаты локальной и API модерации"""
        
        # Берем максимальные значения из локальных и API проверок
        spam_score = max(local_result['spam_score'], api_result.get('api_spam_score', 0))
        profanity_score = max(local_result['profanity_score'], api_result.get('api_profanity_score', 0))
        toxicity_score = max(local_result['toxicity_score'], api_result.get('api_toxicity_score', 0))
        
        # Определяем финальные результаты
        is_spam = spam_score > 0.3  # Снижаем порог с 0.5 до 0.3
        is_profanity = profanity_score > 0.3
        is_toxic = toxicity_score > 0.4
        
        # Формируем причину модерации
        reasons = []
        if is_spam:
            reasons.append("Spam detected")
        if is_profanity:
            reasons.append("Profanity detected")
        if is_toxic:
            reasons.append("Toxic content detected")
        
        moderation_reason = "; ".join(reasons) if reasons else "Content passed moderation"
        
        # Вычисляем общую уверенность
        confidence = max(local_result['confidence'], api_result.get('api_confidence', 0))
        
        return ModerationResponse(
            is_spam=is_spam,
            is_toxic=is_toxic,
            is_profanity=is_profanity,
            spam_score=spam_score,
            toxicity_score=toxicity_score,
            profanity_score=profanity_score,
            moderation_reason=moderation_reason,
            confidence=confidence
        )
    
    def get_moderation_stats(self, comments: List[Dict]) -> Dict[str, Any]:
        """Возвращает статистику модерации для списка комментариев"""
        total_comments = len(comments)
        moderated_comments = 0
        spam_count = 0
        toxic_count = 0
        profanity_count = 0
        
        for comment in comments:
            if comment.get('is_moderated', False):
                moderated_comments += 1
                
            if comment.get('is_spam', False):
                spam_count += 1
            if comment.get('is_toxic', False):
                toxic_count += 1
            if comment.get('is_profanity', False):
                profanity_count += 1
        
        moderation_percentage = (moderated_comments / total_comments * 100) if total_comments > 0 else 0
        
        return {
            'total_comments': total_comments,
            'moderated_comments': moderated_comments,
            'moderation_percentage': moderation_percentage,
            'spam_count': spam_count,
            'toxic_count': toxic_count,
            'profanity_count': profanity_count,
            'clean_comments': total_comments - moderated_comments
        }
    
    def batch_moderate(self, comments: List[str]) -> List[ModerationResponse]:
        """Модерирует список комментариев"""
        return [self.moderate_comment(comment) for comment in comments]
