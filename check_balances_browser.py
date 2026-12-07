#!/usr/bin/env python3
"""
Browser-based wallet balance checker.
Uses Playwright to open blockchain explorer pages for each wallet address
and extract the displayed balance.
"""

import sys
from playwright.sync_api import sync_playwright

ADDRESSES = {
    "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
    "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
    "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
    "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
}

# Mapping of chain to explorer URL template
EXPLORERS = {
    "Ethereum": "https://etherscan.io/address/{address}",
    "Bitcoin": "https://coinmarketcap.com/address/{address}",
    "Solana": "https://solscan.io/address/{address}",
    "TRON": "https://tronscan.org/address/{address}",
}


def get_balance_from_page(page, chain):
    """Extract balance from the explorer page."""
    try:
        url = EXPLORERS[chain].format(address=ADDRESSES[chain])
        page.goto(url, timeout=10000)
        # Wait for content to load
        page.wait_for_load_state("networkidle", timeout=5000)
        
        # Try to find balance text on the page
        import re
        
        if chain == "Ethereum":
            match = re.search(r'Balance\s*[:\-]?\s*([\d,]+\.?\d*)\s*(ETH|eth)', page.content(), re.IGNORECASE)
            if match:
                return f"{match.group(1)} {match.group(2).upper()}"
        
        elif chain == "Bitcoin":
            match = re.search(r'Balance\s*[:\-]?\s*([\d,]+\.?\d*)\s*(BTC|btc)', page.content(), re.IGNORECASE)
            if match:
                return f"{match.group(1)} {match.group(2).upper()}"
        
        elif chain == "Solana":
            match = re.search(r'Balance\s*[:\-]?\s*([\d,]+\.?\d*)\s*(SOL|sol)', page.content(), re.IGNORECASE)
            if match:
                return f"{match.group(1)} {match.group(2).upper()}"
        
        elif chain == "TRON":
            match = re.search(r'Balance\s*[:\-]?\s*([\d,]+\.?\d*)\s*(TRX|trx)', page.content(), re.IGNORECASE)
            if match:
                return f"{match.group(1)} {match.group(2).upper()}"
        
        # Fallback: try to find any number with chain suffix
        match = re.search(r'([\d,]+\.?\d*)\s*(ETH|BTC|SOL|TRX)', page.content(), re.IGNORECASE)
        if match:
            return f"{match.group(1)} {match.group(2).upper()}"
        
        return "Balance not found on page"
    
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    print("=" * 60)
    print("Wallet Balance Check (Browser-based)")
    print("=" * 60)
    
    results = {}
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        for chain in ADDRESSES.keys():
            print(f"\n[{chain}] {ADDRESSES[chain]}")
            balance = get_balance_from_page(page, chain)
            print(f"  Balance: {balance}")
            results[chain] = balance
        
        browser.close()
    
    print("\n" + "=" * 60)
    print("Summary:")
    for chain, balance in results.items():
        print(f"  {chain}: {balance}")
    
    return results


if __name__ == "__main__":
    main()
