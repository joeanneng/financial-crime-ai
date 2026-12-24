# file: src/financial_crime_ai/preprocessing.py
"""Load raw transactions and keep only the rows we can trust."""

import logging

import pandas as pd

from financial_crime_ai.config import get_settings
from financial_crime_ai.errors import DataError

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = ["tx_id", "timestamp", "from_wallet", "to_wallet", "amount"]
TEXT_COLUMNS = ["tx_id", "from_wallet", "to_wallet"]


def clean_transactions(raw: pd.DataFrame) -> pd.DataFrame:
    """Return valid, de-duplicated transactions. Raise DataError if columns are missing."""
    missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing:
        raise DataError(f"Missing columns: {missing}")

    df = raw[REQUIRED_COLUMNS].copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    for col in TEXT_COLUMNS:
        text = df[col].astype("string").str.strip()
        df[col] = text.where(text != "")

    good = df.notna().all(axis=1) & (df["amount"] > 0)
    clean = df[good].drop_duplicates("tx_id").reset_index(drop=True)
    dropped = len(raw) - len(clean)
    if dropped:
        logger.warning("dropped %d of %d rows", dropped, len(raw))
    max_amount = get_settings().max_amount
    too_big = int((clean["amount"] > max_amount).sum())
    if too_big:
        logger.warning("%d rows above max_amount %s, kept anyway", too_big, max_amount)
    return clean
