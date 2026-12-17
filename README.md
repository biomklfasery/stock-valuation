<p align="center">
  <a href="https://biomklfasery.github.io/stock-valuation/">
    <img src="docs/assets/banner.svg" alt="Stock Valuation" width="840">
  </a>
</p>

<a href="https://biomklfasery.github.io/stock-valuation/">⬆️ Open the Stock Valuation website</a>

# Stock Valuation — DCF & Intrinsic Value Calculator

> **Stock valuation** without the spreadsheet: a DCF model that turns free cash flow, growth and discount rate into an intrinsic value per share and a margin of safety.

## What it does
- 10-year DCF with terminal value (Gordon growth).
- Outputs enterprise value, per-share intrinsic value and the margin of safety at your price.
- Zero dependencies, one file of math you can audit.

## Quick start
```bash
python -m stock_valuation dcf --fcf 100 --growth 0.08 --years 10 --discount 0.09 --terminal 0.025 --shares 1000 --price 90
```

## FAQ
**What is stock valuation?** — Estimating what a business is worth (DCF, multiples) to compare with its market price.
**What discount rate should I use?** — Usually 8–12% for US equities; pick one and stay consistent.
**Is this investment advice?** — No.

## Disclaimer
Educational and informational use only. Not investment advice.
