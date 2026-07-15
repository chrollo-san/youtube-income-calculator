import streamlit as st

st.title("YouTube Income Calculator")

views = st.number_input(
    "Total views in the last 30 days",
    min_value=0
)

unit = st.selectbox(
    "Views unit",
    ["K", "M"]
)

rpm = st.number_input(
    "RPM",
    min_value=0.0,
    format="%.2f"
)

K = 1000
M = 1000000

def incomecalculator():
    if unit == "K":
        engaged_views = views * K / 1.9
    elif unit == "M":
        engaged_views = views * M / 1.9

    thousand_engaged_views = engaged_views / 1000
    income = thousand_engaged_views * rpm

    return income

if st.button("Calculate Income"):
    income = incomecalculator()
    st.success(f"Your estimated income is ${income:.2f}")