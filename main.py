#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to /output/entry.txt."""
import os

ENTRY = (
    "Daily Solana Research Formula: 1) 08:00 SGT, cron pulls Helius RPC, "
    "Solscan, DexScreener, Jupiter, DefiLlama, Solana Status, X and GitHub "
    "for top 30 tokens/protocols. 2) AI flags: price/volume \u00b115% in 24h, "
    "liquidity <$100k or -20%, whale move >$50k, unlock/upgrade/outage "
    "within 72h. 3) Verify hits in 2 independent sources; cite links, drop "
    "rumours. 4) Dedupe by mint+event hash; 6h cooldown unless severity "
    "rises. 5) Telegram alert only if score \u22657/10: "
    "what/why/evidence/next action. Quiet day: 'No material change' + SOL, "
    "TVL, fees, top mover. Log everything; review misses weekly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
