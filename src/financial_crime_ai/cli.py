import argparse
import logging
import sys

from financial_crime_ai.config import get_settings
from financial_crime_ai.errors import DataError
from financial_crime_ai.pipeline import WalletPipeline


def main() -> None:
    settings = get_settings()
    logging.basicConfig(
        level=settings.log_level, format="%(asctime)s %(levelname)s %(name)s: %(message)s"
    )
    parser = argparse.ArgumentParser(prog="fincrime")
    parser.add_argument("source", help="transactions CSV")
    parser.add_argument("target", help="where to write wallet features")
    parser.add_argument("--min-transactions", type=int, default=1)
    parser.add_argument("--top", type=int, default=0, help="print the N wallets that sent the most")
    args = parser.parse_args()

    try:
        result = WalletPipeline(args.min_transactions).run_file(args.source, args.target)
    except DataError as exc:
        sys.exit(f"error: {exc}")
    print(f"read {result.rows_in}, dropped {result.rows_dropped}, wallets{len(result.features)}")

    if args.top > 0:
        top = result.features.nlargest(args.top, "sent_total")
        print(f"\nTop {args.top} wallets by sent_total:")
        print(top[["wallet", "sent_total", "sent_count"]].to_string(index=False))
