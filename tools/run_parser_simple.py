#!/usr/bin/env python3
"""
Простой запуск парсера для тестирования
"""

import sys
sys.path.insert(0, '/home/oleg/crypto/tools')

from marketplace_parser import MarketplaceParser

parser = MarketplaceParser()
query = "ноутбук" if len(sys.argv) > 1 else sys.argv[1] if len(sys.argv) > 1 else "ноутбук"
source = sys.argv[2] if len(sys.argv) > 2 else "all"

print(f"=== Парсинг по запросу: {query} ===")
print(f"Источник: {source}\n")

# Parse Ozon
try:
    ozon_result = parser.parse_ozon(query)
    print("Ozon:")
    if 'error' not in ozon_result:
        products = ozon_result.get('products', [])
        for p in products:
            print(f"  - {p['name']}: {p['price']}")
except Exception as e:
    print(f"Ozon ошибка: {e}")

# Parse Wildberries  
try:
    wb_result = parser.parse_wildberries(query)
    print("\nWildberries:")
    if 'error' not in wb_result:
        products = wb_result.get('products', [])
        for p in products:
            print(f"  - {p['name']}: {p['price']}")
except Exception as e:
    print(f"Wildberries ошибка: {e}")
