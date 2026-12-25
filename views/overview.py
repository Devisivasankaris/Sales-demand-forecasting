import streamlit as st

from views.common import load_sales

sales = load_sales()
st.title("Sales demand overview")
recent, before = sales.iloc[-13:].sum(), sales.iloc[-65:-52].sum()
a, b, c = st.columns(3)
a.metric("Units, last 13 weeks", f"{recent:,.0f}", f"{recent / before - 1:+.1%} on last year")
b.metric("Average per week", f"{sales.iloc[-13:].mean():,.0f}")
c.metric("Weeks of history", len(sales))
st.line_chart(sales, y_label="Units")
st.caption("Sample data is synthetic.")
