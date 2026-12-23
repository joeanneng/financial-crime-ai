from dataclasses import dataclass 
from pathlib import Path 

import pandas as pd 

from financial_crime_ai.analytics import wallet_features
from financial_crime_ai.preprocessing import clean_transactions

@dataclass
class AnalysisResult:
    features: pd.DataFrame
    rows_in: int
    rows_kept: int

    @property
    def rows_dropped(self):
        return self.rows_in - self.rows_kept

class WalletPipeline:
    def __init__(self, min_transactions=1):
        self.min_transactions = min_transactions

    def run(self, raw):
        clean = clean_transactions(raw)
        features = wallet_features(clean)
        features = features[features["tx_count"] >= self.min_transactions]
        return AnalysisResult(features, rows_in=len(raw), rows_kept=len(clean))

    def run_file(self, source, target):
        result = self.run(pd.read_csv(source))
        Path(target).parent.mkdir(parents=True, exist_ok=True)
        result.features.to_csv(target, index=False)
        return result