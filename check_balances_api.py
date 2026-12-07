#!/usr/bin/env python3
"""
Check wallet balances using blockchain APIs.
Uses web3.py for Ethereum, and explorer APIs for other chains.
"""

import requests
import json
from web3 import Web3

ADDRESSES = {
    "Ethereum": "0x7bC01f56b42fC568A7c02afa4D580A5e91E04F2D",
    "Bitcoin": "bc1qzdjwkfpd6ty4kknq6qs3zpz2d6raznaucny73r",
    "Solana": "4bnRY7vUYRcGXNngXzZvCSNU43ZuYwYmE8anFD3dQibM",
    "TRON": "TLAPdMYkxWvDWKc4wCo3HAVmRbDbJegCZ1",
}

# Explorer/API URLs
ETHERSCAN_API = "https://api.etherscan.io/api"
BITCOIN_API = "https://blockchair.com/api"
SOLSCAN_API = "https://api.solscan.io/api"
TRONSCAN_API = "https://api.tronscan.org/api"


def check_ethereum_balance(address):
    """Check Ethereum balance using web3.py."""
    try:
        w3 = Web3()
        if not w3.is_connected():
            return "Error: web3 not connected"
        
        # Use a public node
        provider = w3.providers.InfuraProvider("mainnet", "")
        if not provider.connected:
            # Fallback to a public RPC
            provider = w3.providers.Chainrpc("https://eth.llamarpc.com")
        
        balance_wei = w3.eth.get_balance(address)
        balance_eth = w3.from_wei(balance_wei, 'ether')
        return f"{balance_eth:.6f} ETH"
    except Exception as e:
        return f"Error: {str(e)}"


def check_bitcoin_balance(address):
    """Check Bitcoin balance using blockchair API."""
    try:
        resp = requests.get(f"{BITCOIN_API}/address/{address}", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            # Try to find balance in the response
            if "data" in data and "balance" in data["data"]:
                balance_sat = int(data["data"]["balance"])
                balance_btc = balance_sat / 1e8
                return f"{balance_btc:.8f} BTC"
            # Alternative: check for balance in different field
            if "result" in data:
                result = data.get("result", {})
                if "balance" in result:
                    balance_sat = int(result["balance"])
                    return f"{balance_sat / 1e8:.8f} BTC"
        return "Error: Could not fetch balance"
    except Exception as e:
        return f"Error: {str(e)}"


def check_solana_balance(address):
    """Check Solana balance using solscan API."""
    try:
        resp = requests.get(f"{SOLSCAN_API}/balance/{address}", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            # Try to find balance
            if "data" in data and "balance" in data["data"]:
                balance_sol = float(data["data"]["balance"])
                return f"{balance_sol:.6f} SOL"
        return "Error: Could not fetch balance"
    except Exception as e:
        return f"Error: {str(e)}"


def check_tron_balance(address):
    """Check TRON balance using tronscan API."""
    try:
        resp = requests.get(f"{TRONSCAN_API}/balance/{address}", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            # Try to find balance
            if "data" in data and "balance" in data["data"]:
                balance_trx = float(data["data"]["balance"])
                return f"{balance_trx:.6f} TRX"
        return "Error: Could not fetch balance"
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    print("=" * 60)
    print("Wallet Balance Check (API-based)")
    print("=" * 60)
    
    results = {}
    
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
        
        print(f"  Balance: {balance}")
        results[chain] = balance
    
    print("\n" + "=" * 60)
    print("Summary:")
    for chain, balance in results.items():
        print(f"  {chain}: {balance}")
    
    return results


if __name__ == "__main__":
    main()
