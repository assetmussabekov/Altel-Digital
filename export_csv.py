#!/usr/bin/env python3
"""
Скрипт для прямого экспорта результатов в CSV формат
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.main import AIModerationBot
from src.utils.logger import logger

def export_to_csv(url, platform_name="Unknown"):
    """Экспортирует результаты анализа в CSV формат"""
    try:
        print(f"🔄 Анализ и экспорт в CSV: {url}")
        print("=" * 60)
        
        bot = AIModerationBot()
        
        # Запускаем анализ
        result = bot.run_analysis(url, export_format='csv')
        
        if result and result.get('success'):
            print("✅ Анализ завершен успешно!")
            print(f"📊 Комментариев: {result.get('comments_count', 0)}")
            print(f"🛡️  Замодерировано: {result.get('moderated_count', 0)}")
            print(f"📈 Процент модерации: {result.get('moderation_percentage', 0.0):.1f}%")
            print(f"📁 CSV файлы созданы в папке exports/")
            
            # Показываем созданные файлы
            exports_dir = "exports"
            if os.path.exists(exports_dir):
                csv_files = [f for f in os.listdir(exports_dir) if f.endswith('.csv')]
                if csv_files:
                    print("\n📄 Созданные CSV файлы:")
                    for csv_file in sorted(csv_files)[-4:]:  # Показываем последние 4
                        file_path = os.path.join(exports_dir, csv_file)
                        file_size = os.path.getsize(file_path)
                        print(f"   • {csv_file} ({file_size} байт)")
            
            return True
        else:
            print(f"❌ Ошибка анализа: {result.get('error', 'Неизвестная ошибка')}")
            return False
            
    except Exception as e:
        print(f"❌ Непредвиденная ошибка: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url_to_analyze = sys.argv[1]
        export_to_csv(url_to_analyze)
    else:
        # Тестируем на всех платформах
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
        
        print("🤖 AI-бот для модерации социальных сетей ALTEL/TELE2")
        print("📊 Экспорт результатов в CSV формат")
        print("=" * 60)
        
        successful_exports = 0
        total_platforms = len(test_urls)
        
        for name, url in test_urls.items():
            print(f"\n📱 Экспорт {name}...")
            if export_to_csv(url, name):
                successful_exports += 1
        
        print("\n" + "=" * 60)
        print("📋 ИТОГОВАЯ СВОДКА")
        print("=" * 60)
        print(f"Всего платформ: {total_platforms}")
        print(f"Успешно экспортировано: {successful_exports}")
        print(f"Процент успеха: {(successful_exports / total_platforms * 100):.1f}%")
        
        if successful_exports > 0:
            print("\n🎯 Все CSV файлы сохранены в папке exports/")
            print("📄 Форматы файлов:")
            print("   • *_Комментарии.csv - основные данные комментариев")
            print("   • *_Статистика.csv - детальная статистика")
            print("   • *_Сводка.csv - общие показатели")
            print("   • *_combined.csv - объединенные данные")
