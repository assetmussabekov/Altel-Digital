#!/usr/bin/env python3
"""
Скрипт для просмотра содержимого Excel файла с результатами модерации
"""
import pandas as pd
import os
from datetime import datetime

def show_excel_content(filename):
    """Показывает содержимое Excel файла"""
    try:
        # Читаем все листы
        excel_file = pd.ExcelFile(filename)
        
        print(f"📊 Содержимое файла: {filename}")
        print("=" * 60)
        
        # Показываем все листы
        print(f"📋 Листы в файле: {excel_file.sheet_names}")
        print()
        
        # Показываем каждый лист
        for sheet_name in excel_file.sheet_names:
            print(f"📄 Лист: {sheet_name}")
            print("-" * 40)
            
            df = pd.read_excel(filename, sheet_name=sheet_name)
            
            if sheet_name == 'Комментарии':
                # Показываем основные колонки комментариев
                important_cols = ['text', 'author', 'comment_type', 'sentiment', 
                                'language', 'is_moderated', 'suggested_response']
                available_cols = [col for col in important_cols if col in df.columns]
                
                if available_cols:
                    print(df[available_cols].to_string(index=False))
                else:
                    print(df.head().to_string(index=False))
            else:
                # Для статистики и сводки показываем все
                print(df.to_string(index=False))
            
            print("\n")
            
    except Exception as e:
        print(f"❌ Ошибка чтения файла: {e}")

if __name__ == "__main__":
    # Находим самый последний файл
    exports_dir = "exports"
    if os.path.exists(exports_dir):
        files = [f for f in os.listdir(exports_dir) if f.endswith('.xlsx')]
        if files:
            # Сортируем по времени создания
            files.sort(key=lambda x: os.path.getctime(os.path.join(exports_dir, x)), reverse=True)
            latest_file = os.path.join(exports_dir, files[0])
            show_excel_content(latest_file)
        else:
            print("❌ Файлы Excel не найдены в папке exports")
    else:
        print("❌ Папка exports не найдена")
