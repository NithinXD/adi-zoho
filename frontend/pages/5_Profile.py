import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.header("Profile")

token = st.session_state.get("access_token")
if not token:
    st.info("Login to view profile")
    st.stop()

try:
    me = api.get("/users/me", token=token)
except Exception as e:
    st.error(str(e))
    st.stop()

st.write(f"Email: {me['email']}")
full_name = st.text_input("Full name", value=me.get("full_name") or "")
phone = st.text_input("Phone", value=me.get("phone") or "")

if st.button("Save"):
    try:
        me2 = api.patch("/users/me", token=token, json={"full_name": full_name, "phone": phone})
        st.success("Saved")
        st.write(me2)
    except Exception as e:
        st.error(str(e))

st.divider()
st.subheader("Orders")
try:
    orders = api.get("/orders", token=token)
except Exception as e:
    st.error(str(e))
    st.stop()

for o in orders:
    with st.container(border=True):
        st.write(f"Order #{o['id']} — {o['status']} — Total {o['total']}")
        for it in o.get("items", []):
            st.write(f"- {it['product_name_snapshot']} x{it['qty']} ({it['variant_snapshot']})")
