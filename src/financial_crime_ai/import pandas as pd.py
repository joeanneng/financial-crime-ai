import pandas as pd
pd.set_option("display.max_columns", None)   # show every column instead of "..."

raw = pd.read_csv("data/transactions.csv")    # read the raw file
raw.shape                                     # (5003, 5): 5003 rows, 5 columns
raw.tail(3)                                   # the 3 broken rows you planted in week 1

from financial_crime_ai.preprocessing import clean_transactions
clean = clean_transactions(raw)               # cook no. 1: cleaning
clean.shape                                   # (5000, 5): the 3 broken rows are gone

from financial_crime_ai.analytics import wallet_features
features = wallet_features(clean)             # cook no. 2: one row per wallet
features.shape                                # 200 rows, one per wallet
features.head()                               # the first 5 wallets and their numbers

features[features["tx_count"] >= 60].shape    # what --min-transactions 60 would keep (13 wallets in my test)

from financial_crime_ai.pipeline import WalletPipeline
result = WalletPipeline().run(raw)            # the head chef does all of the above in one go
result.rows_in, result.rows_kept, result.rows_dropped   # (5003, 5000, 3)
result.features.nlargest(5, "sent_total")     # exactly what --top 5 prints