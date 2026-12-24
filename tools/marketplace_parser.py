#!/usr/bin/env python3
"""
Автоматический парсер цен на маркетплейсах (Ozon, Wildberries)
Проект для создания платной утилиты - источник дохода
"""

import requests
from bs4 import BeautifulSoup
import json
import time


class MarketplaceParser:
    """Парсер цен товаров на маркетплейсах"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or ""
        self.products_cache = {}
        
    def parse_ozon(self, search_query):
        """Парсинг Ozon по запросу"""
        try:
            url = f"https://www.ozon.ru/search/?text={search_query}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                products = []
                product_elements = soup.select('.product-card-item') or \
                                   soup.select('article.product-list__item')
                                    
                for item in product_elements[:10]:  # Берём первые 10 товаров
                    try:
                        name_elem = item.select_one('.name')
                        price_elem = item.select_one('.price')
                        
                        if name_elem and price_elem:
                            products.append({
                                'name': name_elem.get_text(strip=True),
                                'price': price_elem.get_text(strip=True)
                            })
                    except Exception as e:
                        continue
                        
                return {
                    'source': 'ozon',
                    'query': search_query,
                    'products': products[:5],  # Возвращаем топ-5
                    'timestamp': time.time()
                }
            return {'error': 'Ошибка при парсинге Ozon'}
            
        except Exception as e:
            return {'error': str(e)}
    
    def parse_wildberries(self, search_query):
        """Парсинг Wildberries по запросу"""
        try:
            url = f"https://www.wildberries.ru/catalog/Search.aspx?SearchString={search_query}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                products = []
                product_elements = soup.select('.product-card__name') or \
                                   soup.select('.wbp-list__card-link')
                                    
                for item in product_elements[:10]:
                    try:
                        # Получаем родительский элемент для получения цены
                        parent = item.find_parent()
                        if parent:
                            name_text = parent.get_text(strip=True)
                            
                            # Ищем цену рядом (исправлено: не используется or как оператор на Python 2)
                            price_elem = None
                            try:
                                price_elem = parent.select_one('.product-card__prices')
                                if not price_elem:
                                    price_elem = parent.select_one('.wbp-price-regular__amount')
                                elif not price_elem.get_text():
                                    price_elem = parent.select_one('.product-card__price-block')
                            except:
                                pass
                            
                            if price_elem and name_text.strip():
                                products.append({
                                    'name': name_text.strip(),
                                    'price': price_elem.get_text(strip=True) if price_elem else ""
                                })
                    except Exception as e:
                        continue
                        
                return {
                    'source': 'wildberries',
                    'query': search_query,
                    'products': products[:5],
                    'timestamp': time.time()
                }
            return {'error': 'Ошибка при парсинге Wildberries'}
            
        except Exception as e:
            return {'error': str(e)}


def main():
    """Основная функция для работы с парсером"""
    parser = MarketplaceParser()
    
    search_queries = [
        "ноутбук",
        "телефон xiaomi", 
        "наушники bluetooth"
    ]
    
    for query in search_queries:
        print(f"\n=== Парсинг по запросу: {query} ===")
        
        ozon_result = parser.parse_ozon(query)
        wb_result = parser.parse_wildberries(query)
        
        print(f"\nOzon ({len(ozon_result.get('products', []))} товаров):")
        for product in ozon_result.get('products', []):
            print(f"  - {product['name']}: {product['price']}")
            
        print(f"\nWildberries ({len(wb_result.get('products', []))} товаров):")
        for product in wb_result.get('products', []):
            print(f"  - {product['name']}: {product['price']}")


if __name__ == "__main__":
    main()
