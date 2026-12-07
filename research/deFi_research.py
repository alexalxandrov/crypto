#!/usr/bin/env python3
"""
DeFi earning opportunities researcher.
Uses Playwright to browse DeFi sites and extract earning opportunities.
"""

from playwright.sync_api import sync_playwright
import json


DEFI_SITES = [
    "https://aave.com",
    "https://compound.finance",
    "https://uniswap.org",
    "https://curve.fi",
    "https://sushiswap.org",
    "https://pancakeswap.com",
    "https://lido.fi",
    "https://dao-staking.com",
]


def extract_opportunities(page, url):
    """Extract earning opportunity info from a DeFi page."""
    opportunities = []
    try:
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 10]
        keywords = ["staking", "yield", "reward", "earn", "APR", "annual percentage", "deposit", "liquidity",
                    "liquidity pool", "liquidity mining", "farm", "vault", "pool"]
        for line in lines:
            lower = line.lower()
            if any(kw in lower for kw in keywords):
                opportunities.append(line)
    except Exception as e:
        print(f"Error extracting from {url}: {e}")
    return opportunities


def main():
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for site in DEFI_SITES:
            print(f"\n=== Visiting {site} ===")
            try:
                page = browser.new_page()
                page.goto(site, timeout=15000)
                # Wait a bit for content to load
                page.wait_for_timeout(1000)
                title = page.title()
                print(f"Page title: {title}")
                if title and len(title) > 5:
                    opps = extract_opportunities(page, site)
                    for opp in opps[:5]:
                        print(f"  - {opp[:120]}")
                    results.append({"site": site, "opportunities": opps[:5]})
                else:
                    print("Page did not load properly")
            except Exception as e:
                print(f"Error visiting {site}: {e}")
        browser.close()

    with open("/home/oleg/crypto/research/deFi_opportunities.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nDeFi research complete. Results saved.")


if __name__ == "__main__":
    main()
