# file: src/financial_crime_ai/analytics.py
"""Turn transactions into one row of features per wallet."""

import pandas as pd


def wallet_features(tx: pd.DataFrame) -> pd.DataFrame:
    """One row per wallet: totals, counts, distinct counterparties, net flow."""
    sent = tx.groupby("from_wallet").agg(
        sent_total=("amount", "sum"), sent_count=("tx_id", "count")
    )
    received = tx.groupby("to_wallet").agg(
        received_total=("amount", "sum"), received_count=("tx_id", "count")
    )

    # See every transaction from both sides, then count distinct partners.
    out_side = tx[["from_wallet", "to_wallet"]].set_axis(["wallet", "other"], axis=1)
    in_side = tx[["to_wallet", "from_wallet"]].set_axis(["wallet", "other"], axis=1)
    pairs = pd.concat([out_side, in_side])
    pairs = pairs[pairs["wallet"] != pairs["other"]]  # ignore self-transfers
    partners = pairs.groupby("wallet")["other"].nunique().rename("counterparties")

    features = sent.join(received, how="outer").join(partners, how="left").fillna(0)
    features["tx_count"] = features["sent_count"] + features["received_count"]
    features["net_flow"] = features["received_total"] - features["sent_total"]
    features["avg_sent"] = features["sent_total"] / features["sent_count"].fillna(0).round(2)
    counts = ["sent_count", "received_count", "tx_count", "counterparties"]
    features[counts] = features[counts].astype("int64")
    return features.rename_axis("wallet").reset_index()
