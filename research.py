#!/usr/bin/env python3
"""
Research script for cryptocurrency income opportunities.
Checks balances and potential income sources for each wallet address.
"""

import requests
from datetime import datetime

# Wallet addresses from ADDRESSES.txt
WALLETS = {
    "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
    "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
    "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
    "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
}

def get_eth_balance(address):
    """Check Ethereum balance via Etherscan."""
    try:
        url = f"https://api.etherscan.io/api?module=account&action=balance&address={address}&tag=latest&apikey=0"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if data.get("status") == "1":
                balance_wei = int(data.get("result", 0), 16)
                balance_eth = balance_wei / 1e18
                return balance_eth
    except Exception as e:
        print(f"Ethereum error: {e}")
    return None

def get_btc_balance(address):
    """Check Bitcoin balance via blockchain.info."""
    try:
        url = f"https://blockchain.info/rawaddr/{address}?format=json"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return float(data.get("balance", 0)) / 1e8
    except Exception as e:
        print(f"Bitcoin error: {e}")
    return None

def get_sol_balance(address):
    """Check Solana balance via solscan."""
    try:
        url = f"https://solscan.io/api/address/{address}?format=json"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return float(data.get("balance", 0)) / 1e-9
    except Exception as e:
        print(f"Solana error: {e}")
    return None

def get_tron_balance(address):
    """Check TRON balance via tronscan."""
    try:
        url = f"https://api.tronscan.org/address/{address}?format=json"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return float(data.get("balance", 0))
    except Exception as e:
        print(f"TRON error: {e}")
    return None

def search_opportunities(wallet_name, address):
    """Search for income opportunities related to this wallet."""
    queries = [
        f"{wallet_name} wallet income opportunities",
        f"{wallet_name} crypto bounty",
        f"{wallet_name} DeFi yield farming",
        f"{wallet_name} arbitrage",
    ]
    results = []
    for query in queries:
        try:
            url = "https://duckduckgo.com/html/"
            params = {"q": query}
            headers = {"User-Agent": "Mozilla/5.0 (compatible; ResearchBot/1.0)"}
            resp = requests.get(url, params=params, headers=headers, timeout=10)
            if resp.status_code == 200:
                from bs4 import BeautifulSoup
                soup = BeautifulSoup(resp.text, "html.parser")
                for a in soup.select("a.result__a")[:2]:
                    title = a.get_text()
                    link = a["href"]
                    results.append(f"[{wallet_name}] {title} - {link}")
        except Exception as e:
            pass
    return results

def main():
    print("=" * 60)
    print("CRYPTO INCOME OPPORTUNITY RESEARCH")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print("=" * 60)
    
    for name, addr in WALLETS.items():
        print(f"\n--- {name}: {addr} ---")
        
        if name == "Ethereum":
            balance = get_eth_balance(addr)
            print(f"Ethereum Balance: {balance:.6f} ETH" if balance else "Could not fetch balance")
        elif name == "Bitcoin":
            balance = get_btc_balance(addr)
            print(f"Bitcoin Balance: {balance:.8f} BTC" if balance else "Could not fetch balance")
        elif name == "Solana":
            balance = get_sol_balance(addr)
            print(f"Solana Balance: {balance:.6f} SOL" if balance else "Could not fetch balance")
        elif name == "TRON":
            balance = get_tron_balance(addr)
            print(f"TRON Balance: {balance:.6f} TRX" if balance else "Could not fetch balance")
        
        opportunities = search_opportunities(name, addr)
        if opportunities:
            print("Opportunities found:")
            for opp in opportunities:
                print(f"  - {opp}")
        else:
            print("No specific opportunities found via search.")
    
    print("\n" + "=" * 60)
    print("Research complete.")

if __name__ == "__main__":
    main()
