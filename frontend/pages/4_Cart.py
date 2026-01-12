import os

import streamlit as st
from dotenv import load_dotenv

from api_client import ApiClient

load_dotenv()

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")
api = ApiClient(backend_url)

st.header("Cart")

token = st.session_state.get("access_token")
if not token:
    st.info("Login to view cart")
    st.stop()

try:
    cart = api.get("/cart", token=token)
except Exception as e:
    st.error(str(e))
    st.stop()

items = cart.get("items", [])
if not items:
    st.info("Cart is empty")
else:
    for it in items:
        with st.container(border=True):
            st.write(f"{it['product_name']} — {it['variant_sku']}")
            st.write(f"Size: {it.get('size')}, Color: {it.get('color')}")
            st.write(f"Unit: {it['unit_price']}  Qty: {it['qty']}")
            new_qty = st.number_input("Qty", min_value=0, value=int(it["qty"]), key=f"qty_{it['id']}")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Update", key=f"upd_{it['id']}"):
                    try:
                        api.patch(f"/cart/items/{it['id']}", token=token, json={"qty": int(new_qty)})
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
            with col2:
                if st.button("Remove", key=f"del_{it['id']}"):
                    try:
                        api.delete(f"/cart/items/{it['id']}", token=token)
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))

st.divider()
st.write(f"Subtotal: {cart.get('subtotal', 0)}")

if st.button("Checkout"):
    try:
        order = api.post("/orders/checkout", token=token)
        st.success(f"Order placed: {order['id']}")
    except Exception as e:
        st.error(str(e))
