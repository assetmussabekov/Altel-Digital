"""
Модуль генерации ответов на комментарии
"""
import random
from typing import Dict, List, Optional
from dataclasses import dataclass
from ..processors.classifier import CommentType, SentimentType
from ..processors.language import Language

@dataclass
class ResponseTemplate:
    """Шаблон ответа"""
    template: str
    language: Language
    comment_type: CommentType
    sentiment: SentimentType
    priority: int = 1

class ResponseGenerator:
    """Класс для генерации ответов на комментарии"""
    
    def __init__(self):
        self.templates = self._load_response_templates()
        self.company_info = self._load_company_info()
    
    def _load_response_templates(self) -> List[ResponseTemplate]:
        """Загружает шаблоны ответов"""
        return [
            # Русские шаблоны
            ResponseTemplate(
                template="Спасибо за ваш вопрос! Наши специалисты свяжутся с вами в ближайшее время.",
                language=Language.RUSSIAN,
                comment_type=CommentType.QUESTION,
                sentiment=SentimentType.NEUTRAL,
                priority=1
            ),
            ResponseTemplate(
                template="Благодарим за положительный отзыв! Мы рады, что наши услуги вам нравятся.",
                language=Language.RUSSIAN,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Приносим извинения за неудовлетворительное обслуживание. Мы обязательно разберемся с ситуацией и улучшим качество сервиса.",
                language=Language.RUSSIAN,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Приносим извинения за возникшие неудобства. Мы обязательно разберемся с вашей проблемой.",
                language=Language.RUSSIAN,
                comment_type=CommentType.COMPLAINT,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Спасибо за благодарность! Мы ценим ваше доверие.",
                language=Language.RUSSIAN,
                comment_type=CommentType.THANKS,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Для получения подробной информации о наших тарифах посетите наш сайт или обратитесь в службу поддержки.",
                language=Language.RUSSIAN,
                comment_type=CommentType.QUESTION,
                sentiment=SentimentType.NEUTRAL,
                priority=2
            ),
            ResponseTemplate(
                template="Мы работаем над улучшением качества наших услуг. Ваше мнение очень важно для нас.",
                language=Language.RUSSIAN,
                comment_type=CommentType.COMPLAINT,
                sentiment=SentimentType.NEGATIVE,
                priority=2
            ),
            
            # Казахские шаблоны
            ResponseTemplate(
                template="Сұрағыңыз үшін рахмет! Біздің мамандар сізбен жақын арада байланысады.",
                language=Language.KAZAKH,
                comment_type=CommentType.QUESTION,
                sentiment=SentimentType.NEUTRAL,
                priority=1
            ),
            ResponseTemplate(
                template="Оң пікіріңіз үшін алғыс! Біздің қызметтеріміз сізге ұнайтынына қуаныштымыз.",
                language=Language.KAZAKH,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Қанағатсыз қызмет көрсету үшін кешіріңіз. Біз жағдайды міндетті түрде зерттеп, қызмет сапасын жақсартамыз.",
                language=Language.KAZAKH,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Туындаған ыңғайсыздық үшін кешіріңіз. Біз сіздің мәселеңізді міндетті түрде шешеміз.",
                language=Language.KAZAKH,
                comment_type=CommentType.COMPLAINT,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Алғысыңыз үшін рахмет! Біз сіздің сеніміңізді бағалаймыз.",
                language=Language.KAZAKH,
                comment_type=CommentType.THANKS,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Біздің тарифтер туралы толық ақпарат алу үшін сайтымызға кіріңіз немесе қолдау қызметіне хабарласыңыз.",
                language=Language.KAZAKH,
                comment_type=CommentType.QUESTION,
                sentiment=SentimentType.NEUTRAL,
                priority=2
            ),
            
            # Казахские шаблоны для типа OTHER (универсальные ответы)
            ResponseTemplate(
                template="Сұрағыңыз үшін рахмет! Біздің мамандар сізбен жақын арада байланысады.",
                language=Language.KAZAKH,
                comment_type=CommentType.OTHER,
                sentiment=SentimentType.NEUTRAL,
                priority=1
            ),
            ResponseTemplate(
                template="Пікіріңіз үшін рахмет! Біз сіздің сеніміңізді бағалаймыз.",
                language=Language.KAZAKH,
                comment_type=CommentType.OTHER,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Кешіріңіз, мәселе туралы бізбен байланысыңыз. Біз міндетті түрде шешеміз.",
                language=Language.KAZAKH,
                comment_type=CommentType.OTHER,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            ),
            
            # Смешанные шаблоны
            ResponseTemplate(
                template="Спасибо за ваш вопрос! Біздің мамандар сізбен байланысады.",
                language=Language.MIXED,
                comment_type=CommentType.QUESTION,
                sentiment=SentimentType.NEUTRAL,
                priority=1
            ),
            ResponseTemplate(
                template="Благодарим за отзыв! Пікіріңіз үшін рахмет!",
                language=Language.MIXED,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.POSITIVE,
                priority=1
            ),
            ResponseTemplate(
                template="Приносим извинения за плохое обслуживание. Қанағатсыз қызмет үшін кешіріңіз. Мы обязательно улучшим качество сервиса.",
                language=Language.MIXED,
                comment_type=CommentType.REVIEW,
                sentiment=SentimentType.NEGATIVE,
                priority=1
            )
        ]
    
    def _load_company_info(self) -> Dict[str, str]:
        """Загружает информацию о компании ALTEL/TELE2"""
        return {
            "company_name": "ALTEL/TELE2",
            "services": [
                "Мобильная связь",
                "Интернет",
                "Телевидение",
                "Корпоративные услуги",
                "Роуминг"
            ],
            "contact_info": {
                "website": "www.altel.kz",
                "support_phone": "+7 700 800 08 80",
                "support_email": "support@altel.kz",
                "call_center": "611"
            },
            "tariffs": [
                "Базовый тариф - от 2000 тенге",
                "Стандартный тариф - от 3500 тенге", 
                "Премиум тариф - от 5000 тенге"
            ],
            "coverage": "Покрытие по всему Казахстану",
            "features": [
                "Безлимитный интернет",
                "Безлимитные звонки",
                "Международные звонки",
                "Роуминг в 200+ странах",
                "5G в крупных городах"
            ],
            "activation": {
                "prepaid": "Звонок на номер 515 или использование интернета",
                "postpaid": "Активация через специалистов ЦПиО",
                "sim_replacement": "Замена SIM-карты - 300 тенге"
            },
            "roaming": {
                "internet_abroad": "990 тенге/день",
                "internet_cost": "99 тенге за 1 МБ без пакета",
                "connection": "*125*1#",
                "disconnection": "*125*2#"
            },
            "verification": {
                "imei_check": "*#06#",
                "website": "https://kz-imei.kz/",
                "deadline": "25 мая 2025 года"
            }
        }
    
    def generate_response(self, comment_text: str, comment_type: CommentType, 
                         sentiment: SentimentType, language: Language, 
                         is_moderated: bool = False) -> Optional[str]:
        """
        Генерирует ответ на комментарий
        
        Args:
            comment_text: Текст комментария
            comment_type: Тип комментария
            sentiment: Тональность комментария
            language: Язык комментария
            is_moderated: Замодерирован ли комментарий (спам, токсичность и т.д.)
            
        Returns:
            Сгенерированный ответ или None
        """
        # Не генерируем ответы для замодерированного контента (спам, токсичность)
        if is_moderated:
            return None
        
        # Сначала ищем точное совпадение по типу, тональности и языку
        suitable_templates = [
            template for template in self.templates
            if (template.comment_type == comment_type and 
                template.sentiment == sentiment and
                template.language == language)  # ТОЧНОЕ совпадение языка
        ]
        
        if not suitable_templates:
            # Если нет точного совпадения, ищем по типу комментария и языку
            suitable_templates = [
                template for template in self.templates
                if (template.comment_type == comment_type and 
                    template.language == language)  # ТОЧНОЕ совпадение языка
            ]
        
        if not suitable_templates:
            # Если все еще нет совпадений, ищем по тональности и языку
            suitable_templates = [
                template for template in self.templates
                if (template.sentiment == sentiment and
                    template.language == language)  # ТОЧНОЕ совпадение языка
            ]
        
        if not suitable_templates:
            # Если все еще нет совпадений, используем общие шаблоны для этого языка
            suitable_templates = [
                template for template in self.templates
                if template.language == language  # ТОЧНОЕ совпадение языка
            ]
        
        # Если нет шаблонов для точного языка, используем смешанные шаблоны как последний вариант
        if not suitable_templates:
            suitable_templates = [
                template for template in self.templates
                if template.language == Language.MIXED
            ]
        
        if not suitable_templates:
            return None
        
        # Выбираем шаблон с наивысшим приоритетом
        best_template = min(suitable_templates, key=lambda t: t.priority)
        
        # Персонализируем ответ
        response = self._personalize_response(best_template.template, comment_text)
        
        return response
    
    def _personalize_response(self, template: str, comment_text: str) -> str:
        """Персонализирует ответ на основе комментария"""
        # Определяем язык комментария для персонализации
        from src.processors.language import LanguageDetector
        detector = LanguageDetector()
        detected_lang = detector.detect_language(comment_text)
        
        # Добавляем контактную информацию для вопросов
        if "тариф" in comment_text.lower() or "қызмет" in comment_text.lower():
            if detected_lang.language.value == "kk":
                template += f" Толық ақпарат: {self.company_info['contact_info']['website']}"
            else:
                template += f" Подробности на сайте {self.company_info['contact_info']['website']}"
        
        # Добавляем номер поддержки для жалоб
        if any(word in comment_text.lower() for word in ["проблема", "мәселе", "не работает", "жұмыс істемейді"]):
            if detected_lang.language.value == "kk":
                template += f" Қолдау қызметі: {self.company_info['contact_info']['support_phone']}"
            else:
                template += f" Служба поддержки: {self.company_info['contact_info']['support_phone']}"
        
        return template
    
    def generate_batch_responses(self, comments_data: List[Dict]) -> List[Optional[str]]:
        """Генерирует ответы для списка комментариев"""
        responses = []
        
        for comment_data in comments_data:
            response = self.generate_response(
                comment_text=comment_data.get('text', ''),
                comment_type=comment_data.get('comment_type'),
                sentiment=comment_data.get('sentiment'),
                language=comment_data.get('language'),
                is_moderated=comment_data.get('is_moderated', False)
            )
            responses.append(response)
        
        return responses
    
    def get_company_info(self) -> Dict[str, str]:
        """Возвращает информацию о компании"""
        return self.company_info
    
    def add_custom_template(self, template: ResponseTemplate):
        """Добавляет пользовательский шаблон"""
        self.templates.append(template)
    
    def get_templates_by_language(self, language: Language) -> List[ResponseTemplate]:
        """Возвращает шаблоны для определенного языка"""
        return [t for t in self.templates if t.language in [language, Language.MIXED]]
