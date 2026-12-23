# financial-crime-ai

Turns raw wallet transactions into wallet-level risk features. Synthetic and public data only.

## Run it

```bash
uv sync
uv run python scripts/make_data.py
uv run fincrime data/transactions.csv reports/wallet_features.csv
```

Output: `reports/wallet_features.csv`