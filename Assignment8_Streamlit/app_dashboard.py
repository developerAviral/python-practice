import streamlit as st

st.title("Simple Sales Dashboard")
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}
selected_month = st.selectbox("Select Month", list(sales.keys()))


st.metric(f"Sale in month of {selected_month}", sales.get(selected_month))

st.bar_chart(sales)