# 📊 CSV Экспорт результатов модерации

## ✅ Успешно созданы CSV файлы!

### 📁 Расположение файлов:
**Папка**: `exports/`  
**Последний CSV файл**: `moderation_report_20250920_194249.csv`  
**Полный путь**: `C:\Users\e_zum\altel-AI-bot\altel-AI-bot\exports\moderation_report_20250920_194249.csv`

## 📋 Доступные форматы CSV файлов:

### 1. 🎯 Прямой CSV экспорт (рекомендуется)
- **Файл**: `moderation_report_YYYYMMDD_HHMMSS.csv`
- **Содержимое**: Все данные в одном файле
- **Размер**: ~2.5 KB
- **Кодировка**: UTF-8 с BOM

### 2. 📊 Разделенные CSV файлы (из Excel конвертации)
- **Комментарии**: `moderation_report_YYYYMMDD_HHMMSS_Комментарии.csv`
- **Статистика**: `moderation_report_YYYYMMDD_HHMMSS_Статистика.csv`  
- **Сводка**: `moderation_report_YYYYMMDD_HHMMSS_Сводка.csv`
- **Объединенный**: `moderation_report_YYYYMMDD_HHMMSS_combined.csv`

## 📄 Структура CSV файла:

### Основные колонки:
- **text** - Текст комментария
- **author** - Автор комментария
- **timestamp** - Время создания
- **likes** - Количество лайков
- **replies** - Количество ответов
- **platform** - Платформа (instagram, facebook, vk, youtube)

### Модерация:
- **is_spam** - Спам (True/False)
- **is_toxic** - Токсичность (True/False)
- **is_profanity** - Нецензурная лексика (True/False)
- **spam_score** - Оценка спама (0.0-1.0)
- **toxicity_score** - Оценка токсичности (0.0-1.0)
- **profanity_score** - Оценка нецензурной лексики (0.0-1.0)
- **moderation_reason** - Причина модерации
- **is_moderated** - Замодерирован ли (True/False)

### Классификация:
- **comment_type** - Тип (question, review, complaint, thanks, other)
- **sentiment** - Тональность (positive, negative, neutral)
- **type_confidence** - Уверенность в типе (0.0-1.0)
- **sentiment_confidence** - Уверенность в тональности (0.0-1.0)

### Языковая поддержка:
- **language** - Язык (ru, kk, mixed)
- **language_confidence** - Уверенность в языке (0.0-1.0)
- **russian_ratio** - Доля русского языка (0.0-1.0)
- **kazakh_ratio** - Доля казахского языка (0.0-1.0)

### Ответы:
- **suggested_response** - Предложенный ответ для модератора

## 🚀 Способы получения CSV файлов:

### 1. Через веб-интерфейс:
```bash
# Откройте http://localhost:5000
# Запустите демо для любой платформы
# CSV файлы автоматически создаются в папке exports/
```

### 2. Через командную строку:
```bash
# Прямой экспорт в CSV
python export_csv.py "https://www.instagram.com/altel_kz/"

# Конвертация существующего Excel в CSV
python convert_to_csv.py

# Демо с автоматическим экспортом
python demo.py "https://www.instagram.com/altel_kz/"
```

### 3. Через API:
```bash
# Запустить демо
curl -X POST http://localhost:5000/api/start_demo \
  -H "Content-Type: application/json" \
  -d '{"platform": "Instagram ALTEL", "url": "https://www.instagram.com/altel_kz/"}'

# Скачать файл (замените demo_id на полученный)
curl http://localhost:5000/api/download/demo_1234567890 -o result.csv
```

## 📈 Пример данных в CSV:

```csv
text,author,comment_type,sentiment,language,is_moderated,suggested_response
Отличный пост! 👍,user1,other,neutral,ru,False,"Спасибо за ваш вопрос! Наши специалисты свяжутся с вами в ближайшее время."
Когда будет доступен новый тариф?,user2,other,neutral,ru,False,"Спасибо за ваш вопрос! Наши специалисты свяжутся с вами в ближайшее время. Подробности на сайте www.altel.kz"
Плохое обслуживание в вашем офисе,user3,review,negative,ru,False,"Благодарим за положительный отзыв! Мы рады, что наши услуги вам нравятся."
Спам спам спам купите сейчас!!!,spammer,other,neutral,ru,True,"Спасибо за ваш вопрос! Наши специалисты свяжутся с вами в ближайшее время."
Қазақстанда қандай тариф бар?,kazakh_user,other,neutral,ru,False,"Спасибо за ваш вопрос! Наши специалисты свяжутся с вами в ближайшее время. Подробности на сайте www.altel.kz"
```

## 🔍 Анализ результатов:

### Модерация:
- **is_moderated = True** - комментарий требует внимания модератора
- **spam_score > 0.5** - высокая вероятность спама
- **toxicity_score > 0.4** - токсичный контент
- **profanity_score > 0.3** - нецензурная лексика

### Классификация:
- **comment_type** - автоматическая категоризация комментариев
- **sentiment** - анализ эмоциональной тональности
- **language** - определение языка (русский/казахский/смешанный)

### Ответы:
- **suggested_response** - готовые ответы для модераторов
- Ответы адаптированы под тип комментария и язык
- Учитывается информация о компании ALTEL/TELE2

## 📱 Поддерживаемые платформы:
- ✅ Instagram (ALTEL, TELE2)
- ✅ Facebook (ALTEL, TELE2)  
- ✅ VK (ALTEL, TELE2)
- ✅ YouTube (ALTEL, TELE2)

## 🎯 Ключевые особенности:
- **Автоматическое создание** CSV файлов при каждом анализе
- **Полная статистика** по всем метрикам
- **Многоязычная поддержка** (русский, казахский)
- **Готовые ответы** для модераторов
- **Детальная модерация** с оценками и причинами

**Все CSV файлы создаются автоматически в папке `exports/` при каждом запуске анализа!** 🎉📊
