from bank_aggregation.__main__ import print_balances, print_transactions
from bank_aggregation.aggregator import default_aggregator


def test_print_balances(capsys):
    print_balances(default_aggregator())
    assert capsys.readouterr().out.splitlines() == [
        "Bank 1 | Account ID: 12345 | Balance: 215.5 | Currency: USD",
        "Bank 2 | Account ID: 12345 | Balance: 512.5 | Currency: USD",
    ]


def test_print_transactions(capsys):
    print_transactions(default_aggregator())
    assert capsys.readouterr().out.splitlines() == [
        "Bank 1 | Account ID: 12345 | Amount: 100.0 | Type: CREDIT | Text: Check deposit",
        "Bank 1 | Account ID: 12345 | Amount: 25.5 | Type: DEBIT | Text: Debit card purchase",
        "Bank 1 | Account ID: 12345 | Amount: 225.0 | Type: DEBIT | Text: Rent payment",
        "Bank 2 | Account ID: 12345 | Amount: 125.0 | Type: DEBIT | Text: Amazon.com",
        "Bank 2 | Account ID: 12345 | Amount: 500.0 | Type: DEBIT | Text: Car insurance",
        "Bank 2 | Account ID: 12345 | Amount: 800.0 | Type: CREDIT | Text: Salary",
    ]
