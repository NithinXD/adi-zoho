import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.header("Product")

product_id = st.session_state.get("selected_product_id")
if not product_id:
    st.info("Select a product from Browse")
    st.stop()

try:
    p = api.get(f"/products/{product_id}")
except Exception as e:
    st.error(str(e))
    st.stop()

st.subheader(p["name"])
st.write(p.get("description") or "")
st.write(f"Price: {p['price']} {p['currency']}")

variants = p.get("variants", [])
if not variants:
    st.warning("No variants")
    st.stop()

variant_labels = []
variant_by_label = {}
for v in variants:
    label = f"{v.get('size') or '-'} / {v.get('color') or '-'} (stock {v['stock_qty']})"
    variant_labels.append(label)
    variant_by_label[label] = v

selected_label = st.selectbox("Variant", variant_labels)
qty = st.number_input("Qty", min_value=1, value=1)

if st.button("Add to cart"):
    token = st.session_state.get("access_token")
    if not token:
        st.error("Please login first")
    else:
        v = variant_by_label[selected_label]
        try:
            api.post("/cart/items", token=token, json={"variant_id": v["id"], "qty": int(qty)})
            st.success("Added")
        except Exception as e:
            st.error(str(e))
