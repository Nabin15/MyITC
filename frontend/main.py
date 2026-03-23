import os
import requests
import streamlit as st

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title = "Backend Health Check")
st.title("Backend Health Check")

st.write(f"Backend URL: {API_URL}")
if st.button("check health"):
    response = requests.get(f"{API_URL}/health", timeout=10)
    #response.raise_for_status()
    result = response.json()
    st.success("Connected to backend")
    st.json(result)

    