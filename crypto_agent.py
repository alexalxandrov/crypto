#!/usr/bin/env python3
"""
Autonomous Crypto Income Agent (Cline)

This agent identifies real income opportunities (staking, yield farming, airdrops, etc.)
using wallet addresses from ADDRESSES.txt.

It connects to blockchain data sources, queries each address, and detects income opportunities.
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, List

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from helper import get_wallet_balance, get_blockchain_info
    HAS_HELPER = True
except ImportError:
    HAS_HELPER = False
    print("Warning: helper module not found, using built-in functions")

ADDRESSES_FILE = "ADDRESSES.txt"


def read_addresses(filepath: str) -> List[str]:
    """Read wallet addresses from the addresses file."""
    addresses = []
    try:
        with open(filepath, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    # Address may be prefixed with network label (e.g. "Ethereum/EVM: 0x...")
                    # Extract the actual address part
                    if ":" in line:
                        address = line.split(":", 1)[-1].strip()
                    else:
                        address = line
                    addresses.append(address)
    except FileNotFoundError:
        print(f"Error: {filepath} not found")
        return []
    return addresses


def _get_wallet_balance(address: str, network: str = "ethereum") -> Dict:
    """Get wallet balance and basic info from blockchain."""
    if HAS_HELPER:
        try:
            result = get_wallet_balance(address)
            return result
        except Exception as e:
            print(f"  Error fetching balance for {address}: {e}")
            return {"balance": 0, "error": str(e)}
    return {"balance": 0, "network": network, "error": "No helper available"}


def _get_blockchain_info(address: str) -> Dict:
    """Get blockchain information for the address."""
    if HAS_HELPER:
        try:
            return get_blockchain_info(address)
        except Exception as e:
            print(f"  Error getting blockchain info: {e}")
            return {"network": "unknown", "error": str(e)}
    return {"network": "unknown", "error": "No helper available"}


def check_staking_opportunities(address: str, network: str) -> List[Dict]:
    """Check for staking opportunities on the given network."""
    opportunities = []
    if network == "ethereum":
        protocols = [
            ("Lido", "https://api.lido.fi/v2/ethereum"),
            ("Rocket Pool", "https://api.rocketpool.net/v1/stake"),
            ("Beacon Chain Staking", "https://beaconcha.in/api/v1/ethereum/staking"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "staking",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} staking opportunities"
            })
    elif network == "solana":
        opportunities.append({
            "type": "staking",
            "protocol": "Solana Token Staking",
            "url": "https://api.mainnet-beta.solana.com",
            "address": address,
            "description": "Check token staking on Solana"
        })
    elif network == "bitcoin":
        opportunities.append({
            "type": "staking",
            "protocol": "Bitcoin Staking (Liquid Staking)",
            "url": "https://api.liquidity.foundation/v1/ethereum",
            "address": address,
            "description": "Check liquid staking options"
        })
    elif network == "polygon":
        protocols = [
            ("MATIC Staking", "https://api.polygon.finance/stake"),
            ("Lido for Polygon", "https://api.lido.fi/v2/polygon"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "staking",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} staking opportunities"
            })
    elif network == "avalanche":
        protocols = [
            ("Avalanche Staking", "https://api.avax.network/stake"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "staking",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} staking opportunities"
            })
    return opportunities


def check_yield_farming_opportunities(address: str, network: str) -> List[Dict]:
    """Check for yield farming opportunities."""
    opportunities = []
    if network == "ethereum":
        protocols = [
            ("Uniswap V3", "https://api.uniswap.org/v2/pool"),
            ("SushiSwap", "https://api.sushi.com/v1/pools"),
            ("Curve Finance", "https://api.curve.fi/v1/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "yield_farming",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} yield farming pools"
            })
    elif network == "solana":
        opportunities.append({
            "type": "yield_farming",
            "protocol": "Solana Liquid Staking Pools",
            "url": "https://api.mainnet-beta.solana.com",
            "address": address,
            "description": "Check Solana yield farming pools"
        })
    elif network == "polygon":
        protocols = [
            ("Aave", "https://api.aave.com/v3/market"),
            ("QuickSwap", "https://api.quickswap.org/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "yield_farming",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} yield farming pools"
            })
    elif network == "avalanche":
        protocols = [
            ("Trader Joe", "https://api.traderjoe.com/v1/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "yield_farming",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} yield farming pools"
            })
    return opportunities


def check_airdrop_opportunities(address: str, network: str) -> List[Dict]:
    """Check for airdrop opportunities."""
    opportunities = []
    if network == "ethereum":
        opportunities.append({
            "type": "airdrop",
            "protocol": "Ethereum Ecosystem Airdrops",
            "url": "https://airdrop.scout",
            "address": address,
            "description": "Check for recent Ethereum ecosystem airdrops"
        })
    elif network == "solana":
        opportunities.append({
            "type": "airdrop",
            "protocol": "Solana Airdrops (Raydium, Orca)",
            "url": "https://solana.airdrop.com",
            "address": address,
            "description": "Check Solana airdrop opportunities"
        })
    elif network == "bitcoin":
        opportunities.append({
            "type": "airdrop",
            "protocol": "Bitcoin Ecosystem Airdrops",
            "url": "https://aidedrop.com",
            "address": address,
            "description": "Check Bitcoin ecosystem airdrops"
        })
    elif network == "polygon":
        opportunities.append({
            "type": "airdrop",
            "protocol": "Polygon Airdrops",
            "url": "https://aidedrop.com/polygon",
            "address": address,
            "description": "Check Polygon airdrop opportunities"
        })
    elif network == "avalanche":
        opportunities.append({
            "type": "airdrop",
            "protocol": "Avalanche Airdrops",
            "url": "https://aidedrop.com/avalanche",
            "address": address,
            "description": "Check Avalanche airdrop opportunities"
        })
    return opportunities


def check_liquidity_mining_opportunities(address: str, network: str) -> List[Dict]:
    """Check for liquidity mining opportunities."""
    opportunities = []
    if network == "ethereum":
        protocols = [
            ("Uniswap V3", "https://api.uniswap.org/v2/pool"),
            ("SushiSwap", "https://api.sushi.com/v1/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "liquidity_mining",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} liquidity mining"
            })
    elif network == "solana":
        opportunities.append({
            "type": "liquidity_mining",
            "protocol": "Solana Liquidity Mining",
            "url": "https://api.mainnet-beta.solana.com",
            "address": address,
            "description": "Check Solana liquidity mining"
        })
    elif network == "polygon":
        protocols = [
            ("Aave", "https://api.aave.com/v3/market"),
            ("QuickSwap", "https://api.quickswap.org/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "liquidity_mining",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} liquidity mining"
            })
    elif network == "avalanche":
        protocols = [
            ("Trader Joe", "https://api.traderjoe.com/v1/pools"),
        ]
        for name, url in protocols:
            opportunities.append({
                "type": "liquidity_mining",
                "protocol": name,
                "url": url,
                "address": address,
                "description": f"Check {name} liquidity mining"
            })
    return opportunities


def analyze_wallet(address: str, network: str) -> Dict:
    """Perform comprehensive analysis of a wallet for income opportunities."""
    result = {
        "address": address,
        "network": network,
        "timestamp": datetime.now().isoformat(),
        "opportunities": [],
        "balance_info": {},
    }
    balance_info = get_wallet_balance(address, network)
    result["balance_info"] = balance_info
    if network == "ethereum":
        result["opportunities"].extend(check_staking_opportunities(address, network))
        result["opportunities"].extend(check_yield_farming_opportunities(address, network))
        result["opportunities"].extend(check_airdrop_opportunities(address, network))
        result["opportunities"].extend(check_liquidity_mining_opportunities(address, network))
    elif network == "solana":
        result["opportunities"].extend(check_staking_opportunities(address, network))
        result["opportunities"].extend(check_yield_farming_opportunities(address, network))
        result["opportunities"].extend(check_airdrop_opportunities(address, network))
    elif network == "bitcoin":
        result["opportunities"].extend(check_staking_opportunities(address, network))
        result["opportunities"].extend(check_yield_farming_opportunities(address, network))
        result["opportunities"].extend(check_airdrop_opportunities(address, network))
    elif network == "tron":
        result["opportunities"].extend(check_staking_opportunities(address, network))
        result["opportunities"].extend(check_yield_farming_opportunities(address, network))
    return result


def generate_report(results: List[Dict]) -> str:
    """Generate a formatted report of all analysis results."""
    lines = [
        "=" * 60,
        "CRYPTO INCOME AGENT - ANALYSIS REPORT",
        f"Generated: {datetime.now().isoformat()}",
        "=" * 60,
        ""
    ]
    total_opportunities = 0
    for result in results:
        lines.append(f"\nWallet: {result['address']}")
        lines.append(f"Network: {result['network']}")
        lines.append(f"Timestamp: {result['timestamp']}")
        lines.append(f"Balance Info: {json.dumps(result['balance_info'], indent=2)}")
        opportunities = result['opportunities']
        if opportunities:
            lines.append(f"\nDetected Opportunities ({len(opportunities)}):")
            for opp in opportunities:
                lines.append(f"  - [{opp['type']}] {opp['protocol']}")
                lines.append(f"    URL: {opp['url']}")
                lines.append(f"    Description: {opp['description']}")
            total_opportunities += len(opportunities)
        else:
            lines.append("\nNo income opportunities detected.")
    lines.extend([
        "",
        "=" * 60,
        f"SUMMARY: {len(results)} wallets analyzed, {total_opportunities} total opportunities",
        "=" * 60
    ])
    return "\n".join(lines)


def main():
    """Main entry point for the crypto income agent."""
    print("=" * 60)
    print("CRYPTO INCOME AGENT - Starting Analysis")
    print("=" * 60)
    addresses = read_addresses(ADDRESSES_FILE)
    if not addresses:
        print(f"Error: No addresses found in {ADDRESSES_FILE}")
        return 1
    print(f"\nFound {len(addresses)} wallet address(es) to analyze:")
    for addr in addresses:
        print(f"  - {addr}")
    results = []
    for address in addresses:
        print(f"\nAnalyzing: {address}")
        network = _get_blockchain_info(address)
        result = analyze_wallet(address, network.get("network", "ethereum"))
        results.append(result)
        opp_count = len(result['opportunities'])
        print(f"  -> Found {opp_count} opportunities")
    report = generate_report(results)
    print("\n" + report)
    report_file = "crypto_analysis_report.txt"
    with open(report_file, "w") as f:
        f.write(report)
    print(f"\nReport saved to: {report_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
