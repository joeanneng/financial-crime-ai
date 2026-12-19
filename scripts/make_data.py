"""Create a fake transaction file. Same seed, same file, every time."""

import csv 
import random
from datetime import datetime, timedelta 
from pathlib import Path 

random.seed(42) 
wallets = [f"W{i:04d}" for i in range(200)]
start = datetime(2026, 1, 1)
out = Path("data/transactions.csv")
out.parent.mkdir(exist_ok=True)

with out.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["tx_id", "timestamp", "from_wallet", "to_wallet", "amount"])
    for i in range(5000):
        sender, receiver = random.sample(wallets, 2)
        when = start + timedelta(minutes=random.randint(0, 60 * 24 * 90))
        amount = round(random.lognormvariate(4, 1.2), 2)
        writer.writerow([f"T{i:05d}", when.isoformat(), sender, receiver, amount])
    writer.writerow(["T99997", "not-a-date", "W0001", "W0002", 10])
    writer.writerow(["T99998", start.isoformat(), "", "W0002", 10])
    writer.writerow(["T99999", start.isoformat(), "W0001", "W0002", -5])

print(f"Wrote {out}")        