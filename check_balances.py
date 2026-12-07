#!/usr/bin/env python3
"""
Check balances of crypto wallets from ADDRESSES.txt.
Uses public blockchain explorers/APIs:
- Ethereum: Etherscan API
- Bitcoin: CoinGecko simple balance
- Solana: Solscan API
- TRON: TRON blockchain explorer (public API)
"""

import json
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

ADDRESSES = {
    "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
    "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
    "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
    "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
}


def fetch_json(url, timeout=10):
    """Fetch JSON from URL with error handling."""
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except (URLError, HTTPError, json.JSONDecodeError) as e:
        print(f"  Error fetching {url}: {e}")
        return None


def check_ethereum_balance(address):
    """Check Ethereum balance via Etherscan API."""
    url = "https://api.etherscan.io/api"
    params = {
        "module": "account",
        "action": "balance",
        "address": address,
        "tag": "json",
        "apikey": "0"  # Public API without key
    }
    query = "&".join(f"{k}={v}" for k, v in params.items())
    full_url = f"{url}?{query}"
    result = fetch_json(full_url)
    if result and result.get("status") == "1":
        balance_wei = int(result.get("balance", 0))
        balance_eth = balance_wei / 1e18
        return f"{balance_eth:.6f} ETH"
    return "N/A (no balance data)"


def check_bitcoin_balance(address):
    """Check Bitcoin balance via CoinGecko simple balance API."""
    url = "https://api.coingecko.com/api/v3/simple/balance"
    params = {"ids": "bitcoin", "vs_currencies": "btc"}
    query = "&".join(f"{k}={v}" for k, v in params.items())
    full_url = f"{url}?{query}"
    result = fetch_json(full_url)
    if result and "bitcoin" in result:
        return f"{result['bitcoin']} BTC"
    return "N/A (no balance data)"


def check_solana_balance(address):
    """Check Solana balance via Solscan API."""
    url = "https://api.solscan.io/api"
    params = {
        "module": "account",
        "action": "balance",
        "address": address,
        "apikey": ""  # Public API
    }
    query = "&".join(f"{k}={v}" for k, v in params.items())
    full_url = f"{url}?{query}"
    result = fetch_json(full_url)
    if result and result.get("status") == "1":
        balance_sol = int(result.get("balance", 0))
        return f"{balance_sol / 1e9:.6f} SOL"
    return "N/A (no balance data)"


def check_tron_balance(address):
    """Check TRON balance via TRON blockchain explorer API."""
    url = "https://api.tronscan.org/api/v2/account/" + address
    result = fetch_json(url)
    if result and result.get("status") == "1":
        balance = int(result.get("balance", 0))
        return f"{balance / 1e6:.6f} TRX"
    return "N/A (no balance data)"


def main():
    print("=" * 60)
    print("Crypto Wallet Balance Check")
    print("=" * 60)
    
    for chain, address in ADDRESSES.items():
        print(f"\n[{chain}] {address}")
        if chain == "Ethereum":
            balance = check_ethereum_balance(address)
        elif chain == "Bitcoin":
            balance = check_bitcoin_balance(address)
        elif chain == "Solana":
            balance = check_solana_balance(address)
        elif chain == "TRON":
            balance = check_tron_balance(address)
        else:
            balance = "N/A"
        print(f"  Balance: {balance}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
