import matplotlib.pyplot as plt
import streamlit as st
from statsmodels.tsa.seasonal import STL

from views.common import load_sales

sales = load_sales()
st.title("Explore sales")
st.subheader("Average weekly units by month")
st.bar_chart(sales.groupby(sales.index.month).mean(), x_label="Month", y_label="Units")
st.subheader("Trend, season and remainder")
fig = STL(sales, period=52).fit().plot()
fig.set_size_inches(10, 7)
st.pyplot(fig)
plt.close(fig)
