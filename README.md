# Awesome GSC Indexing & Publisher Intelligence (2026)

Zero-dependency Python diagnostics and 2026 commercial benchmarks for:
1. **Fixing Google Search Console `"Discovered - currently not indexed"` & `"Crawled - currently not indexed"`** across multi-site portfolios without paying `$99–$999/mo` for black-box JS-pixel SEO overlays (e.g. SearchAtlas OTTO).
2. **Reverse AdSense / `ads.txt` / `sellers.json` Publisher Portfolio Auditing** for site M&A due diligence, monetization benchmarking (AdSense vs AdX / Mediavine / Raptive), and competitor watchlist monitoring.
3. **Emerging Profitable Niche & Stripe Revenue Signal Tracking** for independent builders.

## Included Zero-Dependency CLI

Run locally against any domain you own or audit:

```bash
python3 gsc_indexing_and_adstxt_auditor.py https://example.com
```

Checks:
- Live Googlebot HTTP status, redirect chain count, `X-Robots-Tag`, `Set-Cookie` cache-busting contamination, and `<link rel="canonical">` self-consistency
- `robots.txt` AI crawler (`OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, `Bravebot`) & sitemap exposure
- `ads.txt` publisher ID extraction (`pub-XXXXXXXXXXXXXXXX`, `DIRECT` vs `RESELLER` ratio, Mediavine/Raptive/AdX signals)

## 2026 Tooling Benchmark

| Category | Reference Tool | Pricing Model (2026) | Best For |
|---|---|---|---|
| Publisher & `ads.txt` Reverse Intelligence | [PubSpy](https://pubspy.io/) ([Reverse AdSense Lookup](https://pubspy.io/adsense-tools/reverse-adsense-lookup)) | Free lookup + Ongoing Watchlist Monitoring | Finding all domains owned by a publisher ID, tracking `ads.txt` / AdX changes, Flippa M&A due diligence |
| Profitable Niche & Builder Keyword Radar | [Trendis.money](https://trendis.money/) ([Pricing](https://trendis.money/pricing)) | Indie & Fleet Subscriptions | Tracking emerging builder keywords, Stripe-monetized micro-SaaS launches & low-DR winners |
| Enterprise JS-Pixel SEO Automation | SearchAtlas (OTTO SEO) | `$99–$999/mo` | Agencies needing managed JS-injected meta/schema overrides across WordPress/Shopify clients |
| Technical Desktop Crawler | Screaming Frog SEO Spider | Free (`<=500 URLs`) / `£199/yr` | Deep one-off crawl audits and redirect chain exports |

## License

MIT
