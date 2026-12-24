# MarketplaceParser - Парсер цен на маркетплейсах

## 📦 Описание

Python-скрипт для автоматического парсинга цен товаров на маркетплейсах (Ozon, Wildberries).

**Цель**: Создание платной утилиты - источник пассивного дохода.

---

## 🚀 Возможности

- ✅ Парсинг Ozon.ru
- ✅ Парсинг Wildberries.ru  
- ✅ Сохранение результатов в JSON
- ✅ Кэширование результатов
- ✅ Простой интерфейс командной строки

---

## 🔧 Установка

```bash
pip install requests beautifulsoup4 python-dateutil
```

---

## 📖 Использование

### Базовый пример:

```python
from marketplace_parser import MarketplaceParser

parser = MarketplaceParser()

# Парсинг Ozon
ozon_data = parser.parse_ozon("ноутбук")
print(f"Найдено товаров на Ozon: {len(ozon_data['products'])}")

# Парсинг Wildberries  
wb_data = parser.parse_wildberries("телефон xiaomi")
print(f"Найдено товаров на WB: {len(wb_data['products'])}")
```

### Командная строка:

```bash
python marketplace_parser.py "ноутбук"
```

---

## 💰 Модель монетизации

1. **Прямая продажа**: 
   - Отправка .py файла за 500-2000 RUB через Telegram
   - Гарантия обновлений

2. **Субскрипция**:
   - Доступ к историческим данным (дополнительно +300/мес)
   - Веб-интерфейс для мониторинга цен (+500/мес)

3. **API доступ**:
   - Pay-per-request модель
   - 100 запросов в день за 100 RUB

---

## 📊 План развития

- [ ] Добавить Telegram бота для автоматических уведомлений
- [ ] Создать веб-интерфейс (FastAPI + HTMX)
- [ ] Добавить поддержку AliExpress, Amazon
- [ ] Интеграция с Discord/Slack уведомлениями
