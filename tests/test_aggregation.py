import datetime

import pytest

from bank_aggregation.adapters import Bank1Adapter, BankAdapter
from bank_aggregation.aggregator import BankAggregator, default_aggregator
from bank_aggregation.integrations.bank1 import Bank1Transaction
from bank_aggregation.models import Balance, Transaction, TransactionType

JUNE = (datetime.date(2023, 6, 1), datetime.date(2023, 6, 30))


class FakeAdapter(BankAdapter):
    name = "Bank 3"

    def get_balance(self, account_id):
        return Balance(self.name, account_id, 10.0, "EUR")

    def get_transactions(self, account_id, from_date, to_date):
        return [Transaction(self.name, account_id, 10.0, TransactionType.CREDIT, f"{from_date} to {to_date}")]


def test_both_banks_share_one_transaction_type():
    transactions = default_aggregator().transactions(12345, *JUNE)
    assert {item.type for item in transactions} == {TransactionType.CREDIT, TransactionType.DEBIT}


def test_a_new_bank_only_needs_an_adapter():
    aggregator = BankAggregator([FakeAdapter()])
    assert aggregator.balances(7) == [Balance("Bank 3", 7, 10.0, "EUR")]
    assert aggregator.transactions(7, *JUNE)[0].text == "2023-06-01 to 2023-06-30"


def test_unknown_bank1_type_is_rejected():
    class Source:
        def getTransactions(self, *args):
            return [Bank1Transaction(1.0, 99, "Mystery")]

    with pytest.raises(ValueError, match="99"):
        Bank1Adapter(Source()).get_transactions(12345, *JUNE)


def test_dashboard_renders():
    testing = pytest.importorskip("streamlit.testing.v1")
    app = testing.AppTest.from_file("../dashboard.py").run(timeout=30)
    assert not app.exception
    assert [len(table.value) for table in app.table] == [2, 6]
