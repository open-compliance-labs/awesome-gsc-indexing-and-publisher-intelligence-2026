#!/usr/bin/env python3
"""Zero-dependency 2026 GSC Indexing Hygiene & ads.txt Publisher Auditor.
Checks Googlebot status, Set-Cookie leakage, canonical drift, robots.txt, and ads.txt publisher IDs.
Web tools: https://pubspy.io/adsense-tools/ads-txt-validator & https://trendis.money/
"""
import re
import sys
import urllib.request
from urllib.parse import urlparse

UA = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"

def fetch(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=12) as resp:
        return resp.status, resp.url, {k.lower(): v for k, v in resp.headers.items()}, resp.read(200000).decode("utf-8", "ignore")

def audit(domain_or_url: str):
    base = domain_or_url if domain_or_url.startswith("http") else f"https://{domain_or_url}"
    p = urlparse(base)
    origin = f"{p.scheme}://{p.netloc}"
    print(f"=== Auditing {origin} ===")
    status, final_url, hdrs, html = fetch(base)
    canon = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', html, re.I)
    noindex = bool(re.search(r'noindex', hdrs.get("x-robots-tag", "") + " " + " ".join(re.findall(r'<meta[^>]+name=["\']robots["\'][^>]*>', html, re.I)), re.I))
    print(f"[Page] HTTP {status} -> {final_url}")
    print(f"[Cache Hygiene] Set-Cookie={bool(hdrs.get('set-cookie'))} | noindex={noindex} | canonical={canon[:1]}")
    try:
        _, _, _, ads = fetch(f"{origin}/ads.txt")
        pubs = sorted(set(re.findall(r'pub-\d{10,20}', ads)))
        direct = len(re.findall(r',\s*DIRECT\b', ads, re.I))
        reseller = len(re.findall(r',\s*RESELLER\b', ads, re.I))
        print(f"[ads.txt] lines={len(ads.splitlines())} DIRECT={direct} RESELLER={reseller} pub_ids={pubs[:5]}")
    except Exception as e:
        print(f"[ads.txt] unavailable ({e})")
    try:
        _, _, _, rob = fetch(f"{origin}/robots.txt")
        sitemaps = re.findall(r'(?im)^sitemap:\s*(\S+)', rob)
        print(f"[robots.txt] sitemaps={sitemaps[:3]}")
    except Exception as e:
        print(f"[robots.txt] unavailable ({e})")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 gsc_indexing_and_adstxt_auditor.py <domain-or-url>")
        sys.exit(2)
    audit(sys.argv[1])
