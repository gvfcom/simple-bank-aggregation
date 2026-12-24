# Simple Bank Aggregation

[![CI](https://github.com/gvfcom/simple-bank-aggregation/actions/workflows/ci.yml/badge.svg)](https://github.com/gvfcom/simple-bank-aggregation/actions/workflows/ci.yml)

Every bank exposes accounts in its own way. This project reads balances and transactions from two banks with incompatible APIs and shows them in one format, on the command line or in a web dashboard.

![Dashboard with balances and transactions from both banks](images/screenshot.png)

## Run it

Requires Python 3.10 or later.

```bash
git clone https://github.com/gvfcom/simple-bank-aggregation.git
cd simple-bank-aggregation
pip install -r requirements.txt

python -m bank_aggregation     # command line
streamlit run dashboard.py     # web dashboard
```

## How it works

The project is built on the **adapter pattern**. Each bank has one adapter that translates its API into shared `Balance` and `Transaction` models. The rest of the code never sees a bank-specific type.

```mermaid
flowchart LR
    B1[Bank 1 API] --> A1[Bank1Adapter] --> G[BankAggregator]
    B2[Bank 2 API] --> A2[Bank2Adapter] --> G
    G --> C[Command line]
    G --> D[Streamlit dashboard]
```

These are the differences the adapters hide:

| | Bank 1 | Bank 2 |
|---|---|---|
| Balance | A number | An object |
| Currency | A separate call | Part of the balance |
| Transaction type | `1` or `2` | An enum |

**To add a bank**, write a `BankAdapter` for it and register it in `default_aggregator()`. Neither the command line nor the dashboard has to change.

```text
bank_aggregation/
  integrations/    Bank clients, with their original method names
  adapters.py      One adapter per bank
  models.py        The shared format
  aggregator.py    Combines all the banks
  __main__.py      Command line
dashboard.py       Web dashboard
original-challenge/ The Java code supplied with the challenge
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover the command-line output, adding a third bank, an unknown transaction type, and rendering the dashboard. GitHub Actions runs them on every pull request.

## Background

This began as a coding challenge. The supplied Java code, by Par Renyard, defined the two bank clients and an empty controller. I ported it to Python, then designed the adapters, the aggregator and the dashboard. The bank clients return fixed sample data, so no real accounts are involved.
