import streamlit as st

from eda import run_eda
from predict import run_predict

st.set_page_config(
    page_title="Surabaya House Price Prediction",
    layout="wide"
)

menu = ["Home Page", "EDA", "Predict Data"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Home Page":
    st.markdown("""
<div style="
    background-color: white;
    padding: 50px;
    border-radius: 20px;
    box-shadow: 0 20px 20px rgba(0,0,0,0.1);
    max-width: 800px;
    margin: auto;
    text-align: center;
">
    <h1 style="font-size:60px; font-weight:bold; color:black; margin-bottom:20px;">
       Surabaya House Price Prediction
    </h1>
    <p style="font-size:20px; color:gray; margin-bottom:30px;">
        Estimate house prices in Surabaya based on property characteristics
    </p>
    <p style="font-size:14px; color:#888;">
        Use the menu on the left to explore data or predict house prices
    </p>
</div>
""", unsafe_allow_html=True)

elif choice == "EDA":
    run_eda()

elif choice == "Predict Data":
    run_predict()