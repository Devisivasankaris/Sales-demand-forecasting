import streamlit as st

from forecasting import evaluate
from views.common import load_sales, run_backtest

st.title("Compare models")
st.write("Each model forecasts four past quarters using only the data before them.")
results = run_backtest(load_sales())
st.dataframe(evaluate.score(results))
name = st.selectbox("Model", results.model.unique(), index=2)
st.line_chart(results[results.model == name].set_index("week")[["actual", "forecast"]])
