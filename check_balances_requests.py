#!/usr/bin/env python3
"""
Check wallet balances using requests library.
Tries multiple blockchain explorers for each address.
"""

import requests
import re

ADDRESSES = {
    "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
    "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
    "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
    "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
}

# Explorer URLs
EXPLORERS = {
    "Ethereum": "https://etherscan.io/address/{address}",
    "Bitcoin": "https://coinmarketcap.com/address/{address}",
    "Solana": "https://solscan.io/address/{address}",
    "TRON": "https://tronscan.org/address/{address}",
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "text/html,application/xhtml+xml",
}


def fetch_page(url, timeout=15):
    """Fetch a page with requests."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=timeout)
        return resp.text
    except requests.RequestException as e:
        return None


def extract_balance(content, chain):
    """Extract balance from page content."""
    if not content:
        return "N/A (no content)"

    # Common patterns across explorers:
    # - Etherscan: "Balance: $0 across 0 Chain"
    # - Solscan: similar format
    # - TRONScan: similar format
    # - CoinMarketCap: similar format
    #
    # Try multiple patterns in order of specificity
    patterns = [
        # Pattern 1: "Balance: $X" or "Balance: X" (with optional currency suffix)
        r'(?i)balance[:\s]*\$?([\d,.]+)',
        # Pattern 2: "Balance: X.XX" with currency
        r'(?i)balance[:\s]*([\d,.]+)\s*(ETH|BTC|SOL|TRX)',
        # Pattern 3: "Balance: $0 across N Chain"
        r'(?i)balance[:\s]*\$?(\d+(?:\.\d+)?)\s*across',
    ]

    for pattern in patterns:
        match = re.search(pattern, content)
        if match:
            value = match.group(1)
            # Validate it's a number
            try:
                float(value)
                return f"{float(value):.6f} {chain_suffix(chain)}"
            except ValueError:
                continue

    # Fallback: find any standalone number that looks like a balance
    fallback = re.search(r'(?i)(?:balance|amount)[:\s]*\$?([\d,.]+)', content)
    if fallback:
        value = fallback.group(1)
        try:
            float(value)
            return f"{float(value):.6f} {chain_suffix(chain)}"
        except ValueError:
            pass

    return "Balance not found"


def chain_suffix(chain):
    """Return the currency suffix for a chain."""
    suffixes = {
        "Ethereum": "ETH",
        "Bitcoin": "BTC",
        "Solana": "SOL",
        "TRON": "TRX",
    }
    return suffixes.get(chain, "")


def main():
    print("=" * 60)
    print("Wallet Balance Check (Requests-based)")
    print("=" * 60)

    results = {}

    for chain, address in ADDRESSES.items():
        url = EXPLORERS[chain].format(address=address)
        print(f"\n[{chain}] {address}")
        print(f"  URL: {url}")

        content = fetch_page(url)
        if content:
            balance = extract_balance(content, chain)
            print(f"  Balance: {balance}")
            results[chain] = balance
        else:
            print(f"  Error: Failed to fetch page")
            results[chain] = "Error: No content"

    print("\n" + "=" * 60)
    print("Summary:")
    for chain, balance in results.items():
        print(f"  {chain}: {balance}")

    return results


if __name__ == "__main__":
    main()
