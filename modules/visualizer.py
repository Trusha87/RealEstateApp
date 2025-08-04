import streamlit as st

def show_mse(mse):
    st.metric("Model MSE", f"{mse:.2f}")
