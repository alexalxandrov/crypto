#!/usr/bin/env python3
"""
Research script for finding crypto earning opportunities.
Uses web search and DeFi site analysis to find earning methods.
"""

import json
import re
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


def search_duckduckgo(query, max_results=5):
    """Perform a DuckDuckGo search."""
    url = "https://duckduckgo.com/html/"
    headers = {"User-Agent": "Mozilla/5.0 (compatible; CryptoResearchBot/1.0)"}
    params = {"q": query}
    resp = fetch_page(url, timeout=10)
    if not resp:
        return []
    soup = BeautifulSoup(resp, "html.parser")
    results = []
    for a in soup.select("a.result__a"):
        title = a.get_text()
        link = a["href"]
        snippet_el = a.find_next_sibling("a", class_="result__snippet")
        snippet = snippet_el.get_text() if snippet_el else ""
        results.append({"title": title, "link": link, "snippet": snippet})
        if len(results) >= max_results:
            break
    return results


def extract_opportunities(page):
    """Extract earning opportunities from a page."""
    opportunities = []
    try:
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 20]
        keywords = ["staking", "yield", "reward", "earn", "apr", "annual percentage", "airdrop", "deposit"]
        for line in lines:
            lower = line.lower()
            if any(kw in lower for kw in keywords):
                opportunities.append(line)
        opportunities.extend(opportunities[:10])
    except Exception as e:
        print(f"Error extracting from page: {e}")
    return opportunities


def search_deFi_sites():
    """Search DeFi platforms for earning opportunities."""
    sites = [
        "https://aave.com",
        "https://compound.finance",
        "https://uniswap.org",
        "https://curve.fi",
        "https://sushiswap.org",
        "https://pancakeswap.com",
        "https://lido.fi",
        "https://dao-staking.com",
    ]
    all_opportunities = []
    for site in sites:
        print(f"\n=== Visiting {site} ===")
        html = fetch_page(site, timeout=15)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            title = soup.title.get_text() if soup.title else ""
            print(f"Page title: {title}")
            # Extract text and look for earning-related content
            text = soup.get_text()
            lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 10]
            keywords = ["staking", "yield", "reward", "earn", "APR", "deposit", "liquidity", "farm"]
            found = []
            for line in lines:
                lower = line.lower()
                if any(kw in lower for kw in keywords):
                    found.append(line)
            if found:
                print(f"Found {len(found)} earning-related lines:")
                for f in found[:5]:
                    print(f"  - {f[:150]}")
                all_opportunities.extend(found[:5])
    return all_opportunities


def main():
    queries = [
        "crypto staking yield farming opportunities 2026",
        "best DeFi staking platforms earn daily rewards",
        "airdrop aggregator new coins 2026",
    ]

    print("=== Searching for earning opportunities ===")
    search_results = []
    for query in queries:
        print(f"\nSearching: {query}")
        results = search_duckduckgo(query, max_results=5)
        print(f"Found {len(results)} results")
        for item in results:
            print(f"  - {item['title']}: {item['snippet'][:100]}")
        search_results.extend(results)

    # Search DeFi sites directly
    print("\n=== Direct DeFi site analysis ===")
    defi_opportunities = search_deFi_sites()
    
    # Save results
    with open("/home/oleg/crypto/research/search_results.json", "w") as f:
        json.dump(queries, f, indent=2)
    print("\nSearch complete. Results saved.")


if __name__ == "__main__":
    main()
