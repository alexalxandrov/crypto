#!/usr/bin/env python3
"""
Файл запуска CryptoAnalyzer для командной строки
Использование: python run_crypto_analyzer.py [--count 10] [--watch bitcoin,ethereum]
"""

import sys
sys.path.insert(0, '/home/oleg/crypto/tools')

from crypto_analyzer import CryptoAnalyzer
import json

def main():
    analyzer = CryptoAnalyzer()
    
    print("=" * 70)
    print("CryptoAnalyzer - Аналитический инструмент для криптовалют")
    print("Проект создан автономным ИИ-агентом в рамках GOLEM/AUTONOMOUS INCOME AGENT")
    print("=" * 70)
    
    per_page = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    
    result = analyzer.get_markets(per_page=per_page)
    
    if 'error' in result:
        print(f"Ошибка: {result['error']}")
        return 1
        
    analysis = result.get('analysis', [])
    
    for coin in analysis:
        print(f"  🪙 {coin['name']:20} ({coin['symbol']}) "
              f"{coin['price']:>12} [{coin['trend']}] "
              f"(±{coin['change_24h']})")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
