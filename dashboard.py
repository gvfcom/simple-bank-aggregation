"""Web view of the aggregated accounts. Run with: streamlit run dashboard.py"""

import pandas as pd
import streamlit as st

from bank_aggregation.__main__ import ACCOUNT_ID, FROM_DATE, TO_DATE
from bank_aggregation.aggregator import default_aggregator

aggregator = default_aggregator()

balances = pd.DataFrame(
    {"Bank": item.bank, "Account ID": item.account_id, "Balance": item.amount, "Currency": item.currency}
    for item in aggregator.balances(ACCOUNT_ID)
)
transactions = pd.DataFrame(
    {
        "Bank": item.bank,
        "Account ID": item.account_id,
        "Amount": item.amount,
        "Type": item.type.value,
        "Text": item.text,
    }
    for item in aggregator.transactions(ACCOUNT_ID, FROM_DATE, TO_DATE)
)

st.set_page_config(page_title="Simple Bank Aggregation")
st.title("Simple Bank Aggregation App")
st.header("Balances")
st.table(balances.style.format({"Balance": "{:,.2f}"}))
st.header("Transactions")
st.table(transactions.style.format({"Amount": "{:,.2f}"}))
