"""The common format that every bank is translated into."""

from dataclasses import dataclass
from enum import Enum


class TransactionType(Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"


@dataclass(frozen=True)
class Balance:
    bank: str
    account_id: int
    amount: float
    currency: str


@dataclass(frozen=True)
class Transaction:
    bank: str
    account_id: int
    amount: float
    type: TransactionType
    text: str
