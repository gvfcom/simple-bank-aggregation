"""Print balances and transactions from every bank. Run with: python -m bank_aggregation"""

import datetime

from bank_aggregation.aggregator import BankAggregator, default_aggregator

ACCOUNT_ID = 12345
FROM_DATE = datetime.date(2023, 6, 1)
TO_DATE = datetime.date(2023, 6, 30)


def print_balances(aggregator: BankAggregator) -> None:
    for item in aggregator.balances(ACCOUNT_ID):
        print(f"{item.bank} | Account ID: {item.account_id} | Balance: {item.amount} | Currency: {item.currency}")


def print_transactions(aggregator: BankAggregator) -> None:
    for item in aggregator.transactions(ACCOUNT_ID, FROM_DATE, TO_DATE):
        print(
            f"{item.bank} | Account ID: {item.account_id} | Amount: {item.amount} "
            f"| Type: {item.type.value} | Text: {item.text}"
        )


if __name__ == "__main__":
    aggregator = default_aggregator()
    print_balances(aggregator)
    print_transactions(aggregator)
