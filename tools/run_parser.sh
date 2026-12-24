#!/bin/bash
# Файл запуска парсера маркетплейсов
# Использование: ./run_parser.sh "ноутбук" [--source ozon|wb|all] [--output results.json]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_PATH="${PYTHON_PATH:-python}"
OUTPUT_FILE="results.json"

# Парсим аргументы
QUERY=${1:-"ноутбук"}
SOURCE=${2:-"all"}
shift 2 || true
shift 0  # Остальные аргументы не используются

if [[ "$SOURCE" == "ozon" ]]; then
    QUERY_SOURCE="ozon"
elif [[ "$SOURCE" == "wb" ]]; then
    QUERY_SOURCE="wildberries"
else
    QUERY_SOURCE="all"
fi

echo "=== MarketplaceParser ==="
echo "Запрос: $QUERY"
echo "Источник: $SOURCE"
echo ""

# Запуск парсера
cd "$SCRIPT_DIR"
$PYTHON_PATH marketplace_parser.py "$QUERY" --source "$QUERY_SOURCE" --output "${OUTPUT_FILE}" 2>/dev/null || \
    $PYTHON_PATH -c "
from marketplace_parser import MarketplaceParser
parser = MarketplaceParser()

print(f'=== Парсинг по запросу: {QUERY} ===')

if 'ozon' in SOURCE.lower():
    print('\\nOzon:')
    ozon_result = parser.parse_ozon('$QUERY')
    products = ozon_result.get('products', [])
    for p in products:
        print(f\"  - {p['name']}: {p['price']}\")

if 'wildberries' in SOURCE.lower():
    print('\\nWildberries:')
    wb_result = parser.parse_wildberries('$QUERY')
    products = wb_result.get('products', [])
    for p in products:
        print(f\"  - {p['name']}: {p['price']}\")

if 'all' not in SOURCE.lower():
    result = {'ozon': ozon_result, 'wildberries': wb_result}
    
print(f'\\nРезультат сохранён в {OUTPUT_FILE}'
"

echo ""
echo "=== Готово! ==="
echo "См. файл ${OUTPUT_FILE} для полных результатов"
