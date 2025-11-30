#!/bin/bash
# Скрипт для запуска AI-бота модерации социальных сетей

# Проверяем наличие Python
if ! command -v python3 &> /dev/null; then
    echo "Python 3 не найден. Пожалуйста, установите Python 3.8 или выше."
    exit 1
fi

# Проверяем наличие виртуального окружения
if [ ! -d "venv" ]; then
    echo "Создаем виртуальное окружение..."
    python3 -m venv venv
fi

# Активируем виртуальное окружение
source venv/bin/activate

# Устанавливаем зависимости
echo "Устанавливаем зависимости..."
pip install -r requirements.txt

# Проверяем аргументы
if [ $# -eq 0 ]; then
    echo "Использование: $0 <URL> [формат] [опции]"
    echo "Примеры:"
    echo "  $0 'https://www.instagram.com/p/example/'"
    echo "  $0 'https://www.youtube.com/watch?v=example' excel"
    echo "  $0 'https://www.instagram.com/p/example/' csv --verbose"
    echo ""
    echo "Форматы: csv, excel, json (по умолчанию: excel)"
    echo "Опции: --verbose для подробного вывода"
    exit 1
fi

# Запускаем бота
echo "Запускаем AI-бот модерации..."
python src/main.py "$@"

# Деактивируем виртуальное окружение
deactivate
