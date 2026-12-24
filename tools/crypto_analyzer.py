#!/usr/bin/env python3
"""
CryptoAnalyzer - Аналитическая утилита для криптовалюты
Проект для создания платного сервиса с прогнозами и аналитикой

Цель: Создание SaaS-сервиса по анализу криптографии - источник дохода
Модель монетизации: Подписка $5-29/мес + Pay-per-query API
"""

import requests
import json
from datetime import datetime, timedelta


class CryptoAnalyzer:
    """Аналитический инструмент для криптовалюты"""
    
    BASE_URL = "https://api.coingecko.com/api/v3"
    
    def __init__(self):
        self.cache = {}
        
    def get_markets(self, vs_currency='usd', order='market_cap_desc', per_page=50):
        """Получение топ криптовалют"""
        try:
            response = requests.get(
                f"{self.BASE_URL}/coins/markets",
                params={
                    'vs_currency': vs_currency,
                    'order': order,
                    'per_page': per_page,
                    'sparkline': False
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Создаём анализ трендов
                analysis = self._analyze_trends(data)
                
                return {
                    'status': 'success',
                    'timestamp': datetime.now().isoformat(),
                    'data': data,
                    'analysis': analysis
                }
            else:
                return {'error': f'HTTP {response.status_code}'}
        except Exception as e:
            return {'error': str(e)}
    
    def get_coin_data(self, id):
        """Получение данных по конкретной монете"""
        try:
            url = f"{self.BASE_URL}/coins/{id}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                coin_data = response.json()
                
                # Добавляем технические индикаторы
                technicals = self._calculate_technicals(coin_data.get('market_data', {}))
                
                return {
                    'status': 'success',
                    'timestamp': datetime.now().isoformat(),
                    'data': coin_data,
                    'technicals': technicals
                }
            else:
                return {'error': f'HTTP {response.status_code}'}
        except Exception as e:
            return {'error': str(e)}
    
    def _analyze_trends(self, markets_data):
        """Анализ рыночных трендов"""
        if not markets_data or len(markets_data) == 0:
            return 'Не удалось получить данные'
        
        coins = markets_data[:10]  # Берем топ-10
        
        analysis_results = []
        for coin in coins:
            name = coin.get('name', '')
            current_price = coin.get('current_price', 0)
            price_change_24h = coin.get('price_change_percentage_24h', 0)
            
            # Простой анализ тренда
            if price_change_24h > 10:
                trend = "🔺 Сильный рост"
            elif price_change_24h > 5:
                trend = "📈 Рост"
            elif price_change_24h < -10:
                trend = "🔻 Сильное падение"
            elif price_change_24h < -5:
                trend = "📉 Падение"
            else:
                trend = "➡️ Боковик"
            
            analysis_results.append({
                'name': name,
                'symbol': coin.get('symbol', ''),
                'price': f"${current_price:.2f}",
                'change_24h': f"{price_change_24h:+.2f}%",
                'trend': trend
            })
        
        return analysis_results
    
    def _calculate_technicals(self, market_data):
        """Расчёт технических индикаторов"""
        if not market_data:
            return {}
        
        try:
            price = market_data.get('current_price', 0)
            high_24h = market_data.get('high_24h', 0)
            low_24h = market_data.get('low_24h', 0)
            
            if high_24h > 0 and low_24h > 0:
                atr = (high_24h - low_24h) / price * 100
                rsi_approx = min(max(price / (price - low_24h), 0), 100) if price != low_24h else 50
                
                return {
                    'ATRAbsolute': round(atr, 2),
                    'RSIApprox': round(rsi_approx, 1),
                    'volatility': 'Высокая' if atr > 5 else 'Средняя' if atr > 2 else 'Низкая'
                }
            return {}
        except:
            return {}


def main():
    """Основная функция для работы с аналитикой"""
    analyzer = CryptoAnalyzer()
    
    print("=" * 60)
    print("CryptoAnalyzer - Аналитическая утилита")
    print("=" * 60)
    
    # Получить топ криптовалют
    result = analyzer.get_markets(per_page=5)
    
    if 'error' not in result:
        print(f"\nТекущая дата и время: {result['timestamp']}\n")
        
        analysis = result.get('analysis', [])
        for coin in analysis:
            print(f"  🪙 {coin['name']} ({coin['symbol']}): {coin['price']} [{coin['trend']}] "
                  f"(±{coin['change_24h']})")
        
        # Пример вывода аналитики в JSON
        print("\n" + "-" * 60)
        print("Результат доступен для JSON парсинга:")
        print(f"{json.dumps(result, indent=2)[:500]}...")
    else:
        print(f"Ошибка: {result['error']}")


if __name__ == "__main__":
    main()
