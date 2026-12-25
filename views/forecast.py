import streamlit as st

from forecasting import evaluate, predict
from views.common import load_sales, run_backtest

st.title("Forecast and stock")
sales = load_sales()
results = run_backtest(sales)
ranked = list(evaluate.score(results).index)
a, b, c = st.columns(3)
model = a.selectbox("Model", ranked)
horizon = b.slider("Weeks ahead", 4, 13, 13)
stock = c.number_input("Units in stock now", 0, 100000, 5000, 500)

out = predict.forecast(sales, results, model, horizon)
st.line_chart(out.set_index("week")[["low", "forecast", "high"]], y_label="Units")
need, safe = out.forecast.sum(), out.high.sum()
x, y = st.columns(2)
x.metric("Order to meet the forecast", f"{max(need - stock, 0):,.0f}")
y.metric("Order to cover high demand", f"{max(safe - stock, 0):,.0f}")
st.caption("The high case adds up every week’s upper range, so it is deliberately cautious.")
st.dataframe(out, hide_index=True)
st.download_button("Download forecast", out.to_csv(index=False), "forecast.csv", "text/csv")
