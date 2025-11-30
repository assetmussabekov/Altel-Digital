#!/usr/bin/env python3
"""
Тест для проверки работы модератора спама
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.processors.moderator import ContentModerator

def test_spam_detection():
    """Тестирует детекцию спама"""
    moderator = ContentModerator()
    
    test_comments = [
        "Спам! Заработайте миллион за день!",
        "Купите криптовалюту прямо сейчас!",
        "Заработайте миллион за два дня!",
        "Отличный пост! 👍",
        "Когда будет доступен новый тариф?",
        "Плохое обслуживание в вашем офисе"
    ]
    
    print("🧪 Тестирование детекции спама")
    print("=" * 50)
    
    for comment in test_comments:
        result = moderator.moderate_comment(comment)
        print(f"Комментарий: {comment}")
        print(f"  Спам: {result.is_spam} (score: {result.spam_score:.2f})")
        print(f"  Токсичность: {result.is_toxic} (score: {result.toxicity_score:.2f})")
        print(f"  Нецензурная лексика: {result.is_profanity} (score: {result.profanity_score:.2f})")
        print(f"  Замодерирован: {result.is_spam or result.is_toxic or result.is_profanity}")
        print(f"  Причина: {result.moderation_reason}")
        print()

if __name__ == "__main__":
    test_spam_detection()
