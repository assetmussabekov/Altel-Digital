#!/usr/bin/env python3
"""
Скрипт для конвертации Excel файлов в CSV формат
"""
import pandas as pd
import os
from datetime import datetime

def convert_excel_to_csv(excel_file, output_dir="exports"):
    """Конвертирует Excel файл в несколько CSV файлов"""
    try:
        # Читаем Excel файл
        excel_data = pd.ExcelFile(excel_file)
        
        # Получаем имя файла без расширения
        base_name = os.path.splitext(os.path.basename(excel_file))[0]
        
        print(f"📊 Конвертация файла: {excel_file}")
        print(f"📋 Листы в файле: {excel_data.sheet_names}")
        print()
        
        converted_files = []
        
        # Конвертируем каждый лист в отдельный CSV файл
        for sheet_name in excel_data.sheet_names:
            # Читаем данные листа
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            
            # Создаем имя CSV файла
            csv_filename = f"{base_name}_{sheet_name}.csv"
            csv_path = os.path.join(output_dir, csv_filename)
            
            # Сохраняем в CSV с правильной кодировкой
            df.to_csv(csv_path, index=False, encoding='utf-8-sig')
            
            print(f"✅ Создан файл: {csv_filename}")
            print(f"   📄 Лист: {sheet_name}")
            print(f"   📊 Записей: {len(df)}")
            print(f"   📁 Путь: {csv_path}")
            print()
            
            converted_files.append(csv_path)
        
        # Создаем также объединенный CSV файл
        combined_filename = f"{base_name}_combined.csv"
        combined_path = os.path.join(output_dir, combined_filename)
        
        # Объединяем все листы в один файл
        all_data = []
        for sheet_name in excel_data.sheet_names:
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            df['sheet_name'] = sheet_name  # Добавляем колонку с именем листа
            all_data.append(df)
        
        combined_df = pd.concat(all_data, ignore_index=True)
        combined_df.to_csv(combined_path, index=False, encoding='utf-8-sig')
        
        print(f"✅ Создан объединенный файл: {combined_filename}")
        print(f"   📊 Всего записей: {len(combined_df)}")
        print(f"   📁 Путь: {combined_path}")
        print()
        
        converted_files.append(combined_path)
        
        return converted_files
        
    except Exception as e:
        print(f"❌ Ошибка конвертации: {e}")
        return []

def convert_latest_excel():
    """Конвертирует самый последний Excel файл"""
    exports_dir = "exports"
    
    if not os.path.exists(exports_dir):
        print("❌ Папка exports не найдена")
        return
    
    # Находим самый последний Excel файл
    excel_files = [f for f in os.listdir(exports_dir) if f.endswith('.xlsx')]
    
    if not excel_files:
        print("❌ Excel файлы не найдены в папке exports")
        return
    
    # Сортируем по времени создания
    excel_files.sort(key=lambda x: os.path.getctime(os.path.join(exports_dir, x)), reverse=True)
    latest_file = os.path.join(exports_dir, excel_files[0])
    
    print(f"🔄 Конвертация самого последнего файла: {excel_files[0]}")
    print("=" * 60)
    
    converted_files = convert_excel_to_csv(latest_file)
    
    if converted_files:
        print("🎉 Конвертация завершена успешно!")
        print("\n📁 Созданные CSV файлы:")
        for file_path in converted_files:
            file_size = os.path.getsize(file_path)
            print(f"   • {os.path.basename(file_path)} ({file_size} байт)")
    else:
        print("❌ Конвертация не удалась")

if __name__ == "__main__":
    convert_latest_excel()
