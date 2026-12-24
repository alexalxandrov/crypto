#!/usr/bin/env python3
"""
Comprehensive crypto earning opportunity research.
Checks wallet balances, finds DeFi opportunities, bug bounties, and airdrops.
"""

import json
import requests
from bs4 import BeautifulSoup


def fetch_page(url, timeout=15):
    """Fetch page content."""
    try:
        resp = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }, timeout=timeout)
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def check_ethereum_balance(address):
    """Check Ethereum wallet balance via Etherscan API."""
    api_key = "0x"  # Public API key for demo
    url = f"https://api-etherscan.io/api?module=account&action=balance&address={address}&tag=latest&apikey=0x"
    resp = fetch_page(url, timeout=10)
    if resp:
        try:
            data = json.loads(resp)
            if data.get("status") == "1":
                balance = int(data.get("balance", 0), 16)
                return balance
        except:
            pass
    return None


def check_solana_balance(address):
    """Check Solana wallet balance via Solana Explorer API."""
    url = f"https://api.mainnet-beta.solana.com/account/{address}"
    resp = fetch_page(url, timeout=10)
    if resp:
        try:
            data = json.loads(resp)
            return data.get("balance", 0)
        except:
            pass
    return None


def check_trx_balance(address):
    """Check TRON wallet balance via TRON API."""
    url = f"https://api.tronscan.org/v1/address/{address}/balance"
    resp = fetch_page(url, timeout=10)
    if resp:
        try:
            data = json.loads(resp)
            return int(data.get("balance", 0), 16) if isinstance(data.get("balance"), str) else data.get("balance")
        except:
            pass
    return None


def check_btc_balance(address):
    """Check Bitcoin wallet balance via blockchain.info API."""
    url = f"https://blockchair.com/bitcoin/address/{address}"
    resp = fetch_page(url, timeout=10)
    if resp:
        try:
            data = json.loads(resp)
            return int(data.get("data", {}).get("balance", 0))
        except:
            pass
    return None


def check_balances():
    """Check balances of all wallets."""
    addresses = {
        "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
        "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
        "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
        "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
    }
    
    results = {}
    for chain, addr in addresses.items():
        print(f"\nChecking {chain}: {addr[:20]}...")
        if chain == "Ethereum":
            balance = check_ethereum_balance(addr)
        elif chain == "Solana":
            balance = check_solana_balance(addr)
        elif chain == "TRON":
            balance = check_trx_balance(addr)
        elif chain == "Bitcoin":
            balance = check_btc_balance(addr)
        
        results[chain] = {"address": addr, "balance": balance}
        print(f"  Balance: {balance}")
    
    return results


def search_decentralized_exchanges():
    """Search for DeFi earning opportunities on decentralized exchanges."""
    sites = [
        "https://aave.com",
        "https://compound.finance",
        "https://uniswap.org",
        "https://curve.fi",
        "https://pancakeswap.com",
        "https://sushiswap.org",
    ]
    
    opportunities = []
    for site in sites:
        print(f"\n=== Analyzing {site} ===")
        html = fetch_page(site, timeout=15)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            text = soup.get_text()
            lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 10]
            keywords = ["staking", "yield", "reward", "earn", "APR", "deposit", "liquidity"]
            found = []
            for line in lines:
                lower = line.lower()
                if any(kw in lower for kw in keywords):
                    found.append(line)
            if found:
                print(f"  Found {len(found)} earning-related items:")
                for f in found[:3]:
                    print(f"    - {f[:120]}")
                opportunities.extend(found[:5])
    
    return opportunities


def search_airdrop_aggregators():
    """Search for airdrop aggregator websites."""
    queries = [
        "airdrop 2026 list new coins",
        "best airdrop aggregator 2026",
        "airdrop hunting opportunities",
    ]
    
    all_airdrops = []
    for query in queries:
        url = "https://duckduckgo.com/html/"
        headers = {"User-Agent": "Mozilla/5.0 (compatible; CryptoResearchBot/1.0)"}
        params = {"q": query}
        resp = fetch_page(url, timeout=10)
        if resp:
            soup = BeautifulSoup(resp, "html.parser")
            for a in soup.select("a.result__a")[:3]:
                title = a.get_text()
                link = a["href"]
                all_airdrops.append({"title": title, "link": link})
    
    return all_airdrops


def search_bug_bounties():
    """Search for bug bounty opportunities."""
    queries = [
        "crypto bug bounty programs 2026",
        "DeFi security bug bounty",
        "smart contract audit bounty",
    ]
    
    all_bounties = []
    for query in queries:
        url = "https://duckduckgo.com/html/"
        headers = {"User-Agent": "Mozilla/5.0 (compatible; CryptoResearchBot/1.0)"}
        params = {"q": query}
        resp = fetch_page(url, timeout=10)
        if resp:
            soup = BeautifulSoup(resp, "html.parser")
            for a in soup.select("a.result__a")[:3]:
                title = a.get_text()
                link = a["href"]
                all_bounties.append({"title": title, "link": link})
    
    return all_bounties


def main():
    print("=" * 60)
    print("CRYPTO EARNING OPPORTUNITY RESEARCH")
    print("=" * 60)
    
    # Check wallet balances
    print("\n--- WALLET BALANCE CHECK ---")
    balances = check_balances()
    
    # DeFi opportunities
    print("\n--- DEFI OPPORTUNITIES ---")
    defi_opps = search_decentralized_exchanges()
    
    # Airdrop aggregators
    print("\n--- AIRDROP AGGREGATORS ---")
    airdrops = search_airdrop_aggregators()
    
    # Bug bounties
    print("\n--- BUG BOUNTS ---")
    bounties = search_bug_bounties()
    
    # Save results
    with open("/home/oleg/crypto/research/opportunity_finder.json", "w") as f:
        json.dump({
            "balances": balances,
            "defi_opportunities": defi_opps,
            "airdrop_aggregators": airdrops,
            "bug_bounties": bounties,
        }, f, indent=2)
    
    print("\n" + "=" * 60)
    print("RESEARCH COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
