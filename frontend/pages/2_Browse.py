import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.header("Browse Dresses")

q = st.text_input("Search")
col1, col2, col3, col4 = st.columns(4)
with col1:
    min_price = st.number_input("Min price", min_value=0.0, value=0.0)
with col2:
    max_price = st.number_input("Max price", min_value=0.0, value=0.0)
with col3:
    size = st.text_input("Size (exact)")
with col4:
    color = st.text_input("Color (exact)")

sort = st.selectbox("Sort", ["newest", "price_asc", "price_desc"], index=0)
in_stock = st.checkbox("In stock only")

params = {"sort": sort, "limit": 50, "offset": 0}
if q:
    params["q"] = q
if min_price and min_price > 0:
    params["min_price"] = min_price
if max_price and max_price > 0:
    params["max_price"] = max_price
if size:
    params["size"] = size
if color:
    params["color"] = color
if in_stock:
    params["in_stock"] = True

try:
    products = api.get("/products", params=params)
except Exception as e:
    st.error(str(e))
    st.stop()

if not products:
    st.info("No products found")
    st.stop()

for p in products:
    with st.container(border=True):
        st.subheader(p["name"])
        st.caption(p["sku"])
        st.write(p.get("description") or "")
        st.write(f"Price: {p['price']} {p['currency']}")
        if st.button("View", key=f"view_{p['id']}"):
            st.session_state["selected_product_id"] = p["id"]
            st.switch_page("pages/3_Product.py")
