#!/usr/bin/env python3
"""Temporary diagnostic: test live Vinmonopolet search for Cédric Bouchard."""
import json
import re
import urllib.parse
import urllib.request

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "nb-NO,nb;q=0.9,en;q=0.8",
    "Referer": "https://www.vinmonopolet.no/",
}

def producer_to_brand_key(producer_name):
    name = producer_name.lower()
    name = re.sub(r'[^a-zæøå0-9]+', '_', name)
    name = name.strip('_')
    return name

def run_search(query, label):
    params = urllib.parse.urlencode({
        "fields": "FULL",
        "pageSize": 50,
        "currentPage": 0,
        "q": query,
    })
    url = f"https://www.vinmonopolet.no/vmpws/v2/vmp/products/search?{params}"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
    except Exception as e:
        print(f"[{label}] FEIL: {e}")
        return []
    products = data.get("products", [])
    print(f"[{label}] query={query!r} -> {len(products)} treff")
    for p in products[:10]:
        print(f"    - {p.get('name')!r} (id={p.get('code')}) status={p.get('status')}")
    if products:
        print("    FULL JSON FØRSTE PRODUKT:")
        print(json.dumps(products[0], ensure_ascii=False, indent=2)[:3000])
    return products

producer = "Cédric Bouchard"
brand_key = producer_to_brand_key(producer)
print(f"producer_to_brand_key({producer!r}) = {brand_key!r}")
print()

run_search(f"{producer}:relevance", "fallback fritekst only (full json)")
