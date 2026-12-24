"""Bank 2 client, ported from the Java supplied with the challenge. Returns sample data."""

import datetime
from enum import Enum


class Bank2AccountBalance:
    def __init__(self, balance: float, currency: str) -> None:
        self._balance = balance
        self._currency = currency

    def getBalance(self) -> float:
        return self._balance

    def getCurrency(self) -> str:
        return self._currency


class Bank2AccountTransaction:
    class TRANSACTION_TYPES(Enum):
        DEBIT = "DEBIT"
        CREDIT = "CREDIT"

    def __init__(self, amount: float, type: TRANSACTION_TYPES, text: str) -> None:
        self._amount = amount
        self._type = type
        self._text = text

    def getAmount(self) -> float:
        return self._amount

    def getType(self) -> TRANSACTION_TYPES:
        return self._type

    def getText(self) -> str:
        return self._text


class Bank2AccountSource:
    def getBalance(self, accountNum: int) -> Bank2AccountBalance:
        return Bank2AccountBalance(512.5, "USD")

    def getTransactions(
        self, accountNum: int, fromDate: datetime.date, toDate: datetime.date
    ) -> list[Bank2AccountTransaction]:
        types = Bank2AccountTransaction.TRANSACTION_TYPES
        return [
            Bank2AccountTransaction(125.0, types.DEBIT, "Amazon.com"),
            Bank2AccountTransaction(500.0, types.DEBIT, "Car insurance"),
            Bank2AccountTransaction(800.0, types.CREDIT, "Salary"),
        ]
