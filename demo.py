#!/usr/bin/env python3
"""
Демонстрационный скрипт для тестирования AI-бота на всех социальных сетях ALTEL/TELE2
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.main import AIModerationBot
from src.utils.logger import logger

def test_all_platforms():
    """Тестирует бота на всех поддерживаемых платформах"""
    
    # URL-адреса для тестирования
    test_urls = {
        "Instagram ALTEL": "https://www.instagram.com/altel_kz/",
        "Instagram TELE2": "https://www.instagram.com/tele2kazakhstan/",
        "Facebook ALTEL": "https://www.facebook.com/ALTEL5G",
        "Facebook TELE2": "https://www.facebook.com/Tele2KZ",
        "VK ALTEL": "https://vk.com/altel5g",
        "VK TELE2": "https://vk.com/tele2kz",
        "YouTube ALTEL": "https://www.youtube.com/@ALTEL5G/featured",
        "YouTube TELE2": "https://www.youtube.com/user/Tele2Kazakhstan"
    }
    
    bot = AIModerationBot()
    
    print("🤖 AI-бот для модерации социальных сетей ALTEL/TELE2")
    print("=" * 60)
    print("Тестирование всех поддерживаемых платформ...")
    print()
    
    results = {}
    
    for platform_name, url in test_urls.items():
        print(f"📱 Тестирование {platform_name}...")
        print(f"   URL: {url}")
        
        try:
            # Проверяем валидность URL
            if "instagram.com" in url:
                is_valid = bot.instagram_parser.validate_url(url)
            elif "youtube.com" in url:
                is_valid = bot.youtube_parser.validate_url(url)
            elif "facebook.com" in url:
                is_valid = bot.facebook_parser.validate_url(url)
            elif "vk.com" in url:
                is_valid = bot.vk_parser.validate_url(url)
            else:
                is_valid = False
            
            if is_valid:
                print(f"   ✅ URL валиден")
                
                # Запускаем анализ
                report = bot.run_analysis(url, export_format='excel')
                
                if report:
                    results[platform_name] = {
                        'status': 'success',
                        'total_comments': report['summary']['total_comments'],
                        'moderated': report['summary']['moderated_comments'],
                        'moderation_rate': report['summary']['moderation_rate']
                    }
                    print(f"   ✅ Анализ завершен успешно")
                    print(f"   📊 Комментариев: {report['summary']['total_comments']}")
                    print(f"   🛡️  Замодерировано: {report['summary']['moderated_comments']}")
                    print(f"   📈 Процент модерации: {report['summary']['moderation_rate']}%")
                else:
                    results[platform_name] = {'status': 'failed', 'error': 'No report generated'}
                    print(f"   ❌ Ошибка при анализе")
            else:
                results[platform_name] = {'status': 'invalid_url'}
                print(f"   ❌ Некорректный URL")
                
        except Exception as e:
            results[platform_name] = {'status': 'error', 'error': str(e)}
            print(f"   ❌ Ошибка: {str(e)}")
        
        print()
    
    # Выводим итоговую сводку
    print("=" * 60)
    print("📋 ИТОГОВАЯ СВОДКА")
    print("=" * 60)
    
    successful = sum(1 for r in results.values() if r['status'] == 'success')
    total = len(results)
    
    print(f"Всего протестировано платформ: {total}")
    print(f"Успешно обработано: {successful}")
    print(f"Процент успеха: {successful/total*100:.1f}%")
    print()
    
    print("Детальные результаты:")
    for platform, result in results.items():
        status_emoji = {
            'success': '✅',
            'failed': '❌',
            'invalid_url': '⚠️',
            'error': '💥'
        }.get(result['status'], '❓')
        
        print(f"  {status_emoji} {platform}: {result['status']}")
        
        if result['status'] == 'success':
            print(f"      Комментариев: {result['total_comments']}")
            print(f"      Модерация: {result['moderation_rate']}%")
        elif 'error' in result:
            print(f"      Ошибка: {result['error']}")
    
    print()
    print("🎯 Рекомендации:")
    print("- Для продакшена настройте API ключи в config/settings.yaml")
    print("- Увеличьте max_comments для получения большего количества данных")
    print("- Настройте ML модели для улучшения точности модерации")
    print("- Добавьте дополнительные фильтры для специфичных случаев")

def test_specific_url():
    """Тестирует бота на конкретном URL"""
    if len(sys.argv) < 2:
        print("Использование: python demo.py <URL>")
        print("Пример: python demo.py https://www.instagram.com/altel_kz/")
        return
    
    url = sys.argv[1]
    bot = AIModerationBot()
    
    print(f"🤖 Тестирование URL: {url}")
    print("=" * 60)
    
    try:
        report = bot.run_analysis(url, export_format='excel')
        
        if report:
            print("✅ Анализ завершен успешно!")
            print(f"📊 Результаты сохранены в файл Excel")
        else:
            print("❌ Ошибка при анализе")
            
    except Exception as e:
        print(f"💥 Критическая ошибка: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        test_specific_url()
    else:
        test_all_platforms()
