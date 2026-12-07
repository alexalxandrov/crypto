#!/usr/bin/env python3
"""
Research script for finding crypto earning opportunities.
Searches DeFi platforms, staking sites, and airdrop aggregators.
"""

import json
import requests
from playwright.sync_api import sync_playwright


def search_duckduckgo(query, max_results=5):
    """Perform a DuckDuckGo search."""
    url = "https://duckduckgo.com/html/"
    headers = {"User-Agent": "Mozilla/5.0 (compatible; CryptoResearchBot/1.0)"}
    params = {"q": query}
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(resp.text, "html.parser")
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


def main():
    queries = [
        "crypto staking yield farming opportunities 2026",
        "best DeFi staking platforms earn daily rewards",
        "airdrop aggregator new coins 2026",
    ]

    all_opportunities = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for query in queries:
            print(f"\nSearching: {query}")
            results = search_duckduckgo(query, max_results=5)
            print(f"Found {len(results)} results")
            for item in results:
                print(f"  - {item['title']}: {item['snippet'][:100]}")
        browser.close()

    with open("/home/oleg/crypto/research/search_results.json", "w") as f:
        json.dump(queries, f, indent=2)
    print("\nSearch complete. Results saved.")


if __name__ == "__main__":
    main()
