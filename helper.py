import json
import pathlib
import argparse
from typing import Dict
import requests


TASKS_PATH = pathlib.Path('tasks.json')


def load_tasks():
    if not TASKS_PATH.exists():
        raise FileNotFoundError('tasks.json not found in current directory')
    return json.loads(TASKS_PATH.read_text(encoding='utf-8'))


def print_summary(tasks):
    print('=== Task Summary ===')
    for title, content in tasks.items():
        preview = content[:200] + ('...' if len(content) > 200 else '')
        print(f"\n## {title}\n{preview}")


def get_wallet_balance(address: str, network: str = "ethereum") -> Dict:
    """Get wallet balance and basic info from blockchain."""
    try:
        if network == "ethereum":
            # Use a public API to fetch Ethereum balance
            url = f"https://api.etherscan.io/api?module=account&action=balance&address={address}&key=demo"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "1":
                    balance_str = data.get("result", "0")
                    return {"balance": int(balance_str), "network": network}
        elif network == "bitcoin":
            url = f"https://api.blockchair.com/bitcoin/address/{address}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                balance_str = data.get("data", {}).get("balance", "0")
                return {"balance": int(balance_str), "network": network}
        elif network == "solana":
            # Solana balance via RPC
            url = f"https://api.mainnet-beta.solana.com"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                balance_str = data.get("balance", "0")
                return {"balance": int(balance_str), "network": network}
        elif network == "tron":
            url = f"https://api.tronscan.org/address/{address}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                balance_str = data.get("balance", "0")
                return {"balance": int(balance_str), "network": network}
    except Exception as e:
        pass
    return {"balance": 0, "error": str(e) if 'e' in locals() else "No helper available"}


def get_blockchain_info(address: str) -> Dict:
    """Get blockchain information for the address."""
    try:
        # Detect network from address format
        if address.startswith("0x"):
            network = "ethereum"
        elif address.startswith("bc1"):
            network = "bitcoin"
        elif address.startswith("4") or address.startswith("5"):
            network = "solana"
        elif address.startswith("T"):
            network = "tron"
        else:
            network = "unknown"

        if network == "ethereum":
            return {"network": "ethereum", "info": "Ethereum mainnet"}
        elif network == "bitcoin":
            return {"network": "bitcoin", "info": "Bitcoin mainnet"}
        elif network == "solana":
            return {"network": "solana", "info": "Solana mainnet"}
        elif network == "tron":
            return {"network": "tron", "info": "TRON mainnet"}
    except Exception as e:
        pass
    return {"network": "unknown", "error": str(e) if 'e' in locals() else "No helper available"}


def main():
    parser = argparse.ArgumentParser(description='Crypto Agent helper')
    parser.add_argument('--list', action='store_true', help='List all sections')
    args = parser.parse_args()
    tasks = load_tasks()
    if args.list:
        print_summary(tasks)
    else:
        print('No action specified. Use --list to show tasks.')

if __name__ == '__main__':
    main()
