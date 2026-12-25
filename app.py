import streamlit as st

st.set_page_config(page_title="Demand forecasting", layout="wide")
st.navigation([
    st.Page("views/overview.py", title="Overview", default=True),
    st.Page("views/explore.py", title="Explore sales"),
    st.Page("views/models.py", title="Compare models"),
    st.Page("views/forecast.py", title="Forecast and stock"),
]).run()
