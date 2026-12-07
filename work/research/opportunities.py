#!/usr/bin/env python3
"""
Research script for crypto income opportunities.
Searches for bug bounty programs, DeFi vulnerabilities, and arbitrage opportunities.
Uses browser automation utilities from browser.py.
"""

import sys
import os

# Add project root to path so 'browser' module can be found
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from browser import fetch, search_duckduckgo, get_tomorrow_date
from datetime import date

def search_yield_farms():
    """Search for yield farming opportunities on major DeFi protocols."""
    print("=== Yield Farming Opportunities ===")
    protocols = [
        "uniswap", "aave", "compound", "curve", "balancer", "synthetix"
    ]
    results = []
    for protocol in protocols:
        query = f"{protocol} yield farming 2026"
        print(f"\nSearching: {query}")
        try:
            html = fetch(f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}", timeout=10)
            if html:
                soup = BeautifulSoup(html, "html.parser")
                for a in soup.select("a.result__a")[:3]:
                    title = a.get_text(strip=True)
                    link = a["href"]
                    print(f"  - {title}")
                    results.append({"protocol": protocol, "title": title, "link": link})
        except Exception as e:
            print(f"  Error: {e}")
    return results

def search_airdrops():
    """Search for airdrop opportunities."""
    print("\n=== Airdrop Opportunities ===")
    query = "crypto airdrop 2026"
    print(f"Searching: {query}")
    try:
        html = fetch(f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}", timeout=10)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.select("a.result__a")[:5]:
                title = a.get_text(strip=True)
                link = a["href"]
                print(f"  - {title}")
    except Exception as e:
        print(f"  Error: {e}")

def search_staking():
    """Search for staking opportunities."""
    print("\n=== Staking Opportunities ===")
    query = "crypto staking rewards 2026"
    print(f"Searching: {query}")
    try:
        html = fetch(f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}", timeout=10)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.select("a.result__a")[:5]:
                title = a.get_text(strip=True)
                link = a["href"]
                print(f"  - {title}")
    except Exception as e:
        print(f"  Error: {e}")

def check_wallet_security():
    """Check for wallet security issues and unclaimed funds."""
    print("\n=== Wallet Security Research ===")
    query = "crypto wallet security vulnerabilities unclaimed funds"
    print(f"Searching: {query}")
    try:
        html = fetch(f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}", timeout=10)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.select("a.result__a")[:5]:
                title = a.get_text(strip=True)
                link = a["href"]
                print(f"  - {title}")
    except Exception as e:
        print(f"  Error: {e}")

def main():
    print("=== Crypto Income Opportunities Research ===\n")
    
    # 1. Yield farming opportunities
    yield_farms = search_yield_farms()
    
    # 2. Airdrop opportunities
    search_airdrops()
    
    # 3. Staking opportunities
    search_staking()
    
    # 4. Wallet security research
    check_wallet_security()
    
    print("\n=== Research Complete ===")
    print(f"Found {len(yield_farms)} yield farming leads")

if __name__ == "__main__":
    main()

