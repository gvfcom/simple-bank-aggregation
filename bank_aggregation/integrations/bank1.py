"""Bank 1 client, ported from the Java supplied with the challenge. Returns sample data."""

import datetime


class Bank1Transaction:
    TYPE_CREDIT = 1
    TYPE_DEBIT = 2

    def __init__(self, amount: float, type: int, text: str) -> None:
        self._amount = amount
        self._type = type
        self._text = text

    def getAmount(self) -> float:
        return self._amount

    def getType(self) -> int:
        return self._type

    def getText(self) -> str:
        return self._text


class Bank1AccountSource:
    def getAccountBalance(self, accountId: int) -> float:
        return 215.5

    def getAccountCurrency(self, accountId: int) -> str:
        return "USD"

    def getTransactions(
        self, accountId: int, fromDate: datetime.date, toDate: datetime.date
    ) -> list[Bank1Transaction]:
        return [
            Bank1Transaction(100.0, Bank1Transaction.TYPE_CREDIT, "Check deposit"),
            Bank1Transaction(25.5, Bank1Transaction.TYPE_DEBIT, "Debit card purchase"),
            Bank1Transaction(225.0, Bank1Transaction.TYPE_DEBIT, "Rent payment"),
        ]
