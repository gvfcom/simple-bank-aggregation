import datetime
from collections.abc import Iterable

from bank_aggregation.adapters import Bank1Adapter, Bank2Adapter, BankAdapter
from bank_aggregation.integrations.bank1 import Bank1AccountSource
from bank_aggregation.integrations.bank2 import Bank2AccountSource
from bank_aggregation.models import Balance, Transaction


class BankAggregator:
    """Collects balances and transactions from any number of banks."""

    def __init__(self, adapters: Iterable[BankAdapter]) -> None:
        self._adapters = list(adapters)

    def balances(self, account_id: int) -> list[Balance]:
        return [adapter.get_balance(account_id) for adapter in self._adapters]

    def transactions(
        self, account_id: int, from_date: datetime.date, to_date: datetime.date
    ) -> list[Transaction]:
        return [
            transaction
            for adapter in self._adapters
            for transaction in adapter.get_transactions(account_id, from_date, to_date)
        ]


def default_aggregator() -> BankAggregator:
    """The banks the application connects to. Register a new bank here."""
    return BankAggregator([Bank1Adapter(Bank1AccountSource()), Bank2Adapter(Bank2AccountSource())])
