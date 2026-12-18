<p align="center">
  <a href="https://biomklfasery.github.io/stock-valuation/">
    <img src="docs/assets/banner.svg" alt="Stock Valuation" width="840">
  </a>
</p>

<a href="https://biomklfasery.github.io/stock-valuation/">⬆️ Open the Stock Valuation website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Stock Valuation</h1>

<p align="center"><em>Stock valuation — DCF, intrinsic value and margin of safety. Pure Python.</em></p>

---

## What it does

- 10-year DCF with Gordon terminal value
- Per-share intrinsic value and margin of safety at your price
- Zero dependencies — one auditable file of math

## Quick start

```bash
git clone https://github.com/biomklfasery/stock-valuation
cd stock-valuation
python -m stock_valuation dcf --fcf 100 --growth 0.08 --years 10 --discount 0.09 --terminal 0.025 --shares 1000 --price 90
```

Sample output:

```text
→ Intrinsic value per share: $2.39
```

## Commands

| Command | What it does |
|---|---|
| `dcf --fcf F --shares S [--growth G] [--discount D] [--terminal T] [--years N] [--price P]` | intrinsic value per share + margin of safety |

## FAQ

**What is stock valuation?** — Estimating what a business is worth (DCF, multiples) to compare with its market price.

**What discount rate should I use?** — Usually 8–12% for US equities; pick one and stay consistent.

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{stock-valuation,
  title = {Stock Valuation},
  author = {biomklfasery},
  year = {2026},
  url = {https://github.com/biomklfasery/stock-valuation}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/biomklfasery/stock-valuation

## Markets & indices

Use it on any US-listed company — S&P 500, Nasdaq-100 or Dow Jones Industrial Average constituents, as well as ADRs tied to the Hang Seng Index or FTSE 100 — with your own free-cash-flow assumptions.

<!-- Last updated: 2026-12-18 -->
