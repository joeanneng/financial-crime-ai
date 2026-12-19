# file: scripts/run_analysis.py
from pathlib import Path

from financial_crime_ai.analytics import wallet_features
from financial_crime_ai.preprocessing import load_transactions

tx = load_transactions("data/transactions.csv")
features = wallet_features(tx)
Path("reports").mkdir(exist_ok=True)
features.to_csv("reports/wallet_features.csv", index=False)
print(f"{len(tx)} clean transactions, {len(features)} wallets")
print(features.head(3).to_string(index=False))