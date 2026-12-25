import streamlit as st

from forecasting import data, evaluate


@st.cache_data
def load_sales():
    if not data.DATA_FILE.exists():
        data.generate()
    return data.load()


@st.cache_data(show_spinner="Running backtests")
def run_backtest(sales):
    return evaluate.backtest(sales)
