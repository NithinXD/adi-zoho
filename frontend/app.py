import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

st.set_page_config(page_title="Dress Shop", layout="wide")

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.title("Dress Shop")

if "access_token" not in st.session_state:
    st.session_state.access_token = None

if st.session_state.access_token:
    st.success("Logged in")
else:
    st.info("Not logged in")

st.write("Use the pages in the sidebar: Browse, Cart, Profile, Auth")
