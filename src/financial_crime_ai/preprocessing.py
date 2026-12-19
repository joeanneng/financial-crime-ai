# file: src/financial_crime_ai/preprocessing.py
"""Load raw transactions and keep only the rows we can trust."""

import pandas as pd

REQUIRED_COLUMNS = ["tx_id", "timestamp", "from_wallet", "to_wallet", "amount"]
TEXT_COLUMNS = ["tx_id", "from_wallet", "to_wallet"]


def clean_transactions(raw):
    missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = raw[REQUIRED_COLUMNS].copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    for col in TEXT_COLUMNS:
        text = df[col].astype("string").str.strip()
        df[col] = text.where(text != "")

    good = df.notna().all(axis=1) & (df["amount"] > 0)
    return df[good].drop_duplicates("tx_id").reset_index(drop=True)


def load_transactions(path):
    return clean_transactions(pd.read_csv(path))