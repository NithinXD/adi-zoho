import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.header("Auth")

if "access_token" not in st.session_state:
    st.session_state.access_token = None

mode = st.radio("Mode", ["Login", "Register"], horizontal=True)

email = st.text_input("Email")
password = st.text_input("Password", type="password")
full_name = None
if mode == "Register":
    full_name = st.text_input("Full name")

if st.button(mode):
    try:
        if mode == "Login":
            resp = api.post("/auth/login", json={"email": email, "password": password})
        else:
            resp = api.post("/auth/register", json={"email": email, "password": password, "full_name": full_name})
        st.session_state.access_token = resp["access_token"]
        st.success("Success")
    except Exception as e:
        st.error(str(e))

if st.session_state.access_token:
    if st.button("Logout"):
        st.session_state.access_token = None
        st.info("Logged out")
