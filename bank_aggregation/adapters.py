"""One adapter per bank. Each one hides that bank's API behind the BankAdapter interface."""

import datetime
from abc import ABC, abstractmethod

from bank_aggregation.integrations.bank1 import Bank1AccountSource, Bank1Transaction
from bank_aggregation.integrations.bank2 import (
    Bank2AccountSource,
    Bank2AccountTransaction,
)
from bank_aggregation.models import Balance, Transaction, TransactionType

BANK1_TYPES = {
    Bank1Transaction.TYPE_CREDIT: TransactionType.CREDIT,
    Bank1Transaction.TYPE_DEBIT: TransactionType.DEBIT,
}
BANK2_TYPES = {
    Bank2AccountTransaction.TRANSACTION_TYPES.CREDIT: TransactionType.CREDIT,
    Bank2AccountTransaction.TRANSACTION_TYPES.DEBIT: TransactionType.DEBIT,
}


class BankAdapter(ABC):
    name: str

    @abstractmethod
    def get_balance(self, account_id: int) -> Balance: ...

    @abstractmethod
    def get_transactions(
        self, account_id: int, from_date: datetime.date, to_date: datetime.date
    ) -> list[Transaction]: ...


class Bank1Adapter(BankAdapter):
    name = "Bank 1"

    def __init__(self, source: Bank1AccountSource) -> None:
        self._source = source

    def get_balance(self, account_id: int) -> Balance:
        return Balance(
            self.name,
            account_id,
            self._source.getAccountBalance(account_id),
            self._source.getAccountCurrency(account_id),
        )

    def get_transactions(
        self, account_id: int, from_date: datetime.date, to_date: datetime.date
    ) -> list[Transaction]:
        return [
            Transaction(self.name, account_id, item.getAmount(), self._to_type(item.getType()), item.getText())
            for item in self._source.getTransactions(account_id, from_date, to_date)
        ]

    def _to_type(self, code: int) -> TransactionType:
        if code not in BANK1_TYPES:
            raise ValueError(f"{self.name} returned an unknown transaction type: {code!r}")
        return BANK1_TYPES[code]


class Bank2Adapter(BankAdapter):
    name = "Bank 2"

    def __init__(self, source: Bank2AccountSource) -> None:
        self._source = source

    def get_balance(self, account_id: int) -> Balance:
        balance = self._source.getBalance(account_id)
        return Balance(self.name, account_id, balance.getBalance(), balance.getCurrency())

    def get_transactions(
        self, account_id: int, from_date: datetime.date, to_date: datetime.date
    ) -> list[Transaction]:
        return [
            Transaction(self.name, account_id, item.getAmount(), BANK2_TYPES[item.getType()], item.getText())
            for item in self._source.getTransactions(account_id, from_date, to_date)
        ]
