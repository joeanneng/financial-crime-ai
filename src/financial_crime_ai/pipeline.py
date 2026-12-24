import logging
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from financial_crime_ai.analytics import wallet_features
from financial_crime_ai.errors import DataError
from financial_crime_ai.preprocessing import clean_transactions

logger = logging.getLogger(__name__)


@dataclass
class AnalysisResult:
    features: pd.DataFrame
    rows_in: int
    rows_kept: int

    @property
    def rows_dropped(self) -> int:
        return self.rows_in - self.rows_kept


class WalletPipeline:
    def __init__(self, min_transactions: int = 1) -> None:
        if min_transactions < 1:
            raise ValueError("min_transactions must be 1 or more")
        self.min_transactions = min_transactions

    def run(self, raw: pd.DataFrame) -> AnalysisResult:
        clean = clean_transactions(raw)
        features = wallet_features(clean)
        features = features[features["tx_count"] >= self.min_transactions]
        logger.info("built features for %d wallets", len(features))
        return AnalysisResult(features, rows_in=len(raw), rows_kept=len(clean))

    def run_file(self, source: str | Path, target: str | Path) -> AnalysisResult:
        try:
            raw = pd.read_csv(source)
        except FileNotFoundError as exc:
            raise DataError(f"No such file: {source}") from exc
        except pd.errors.EmptyDataError as exc:
            raise DataError(f"File is empty: {source}") from exc
        result = self.run(raw)
        Path(target).parent.mkdir(parents=True, exist_ok=True)
        result.features.to_csv(target, index=False)
        return result
