import streamlit as st

# ---------------------- APP CONFIG ----------------------
st.set_page_config(page_title="Costco Shopping App", layout="wide")

st.title("🛒 Costco Online Shopping (Demo)")
st.write("Browse products and add them to your cart!")

# ---------------------- PRODUCT DATA ----------------------
products = {
    "Kirkland Almonds 1.36kg": 19.99,
    "Rotisserie Chicken": 7.99,
    "Kirkland Shampoo 2-Pack": 12.49,
    "Organic Eggs 24-Pack": 8.99,
    "Kirkland Greek Yogurt 2kg": 9.49,
    "AAA Beef Steak Pack": 35.99,
}

# ---------------------- SIDEBAR CART ----------------------
st.sidebar.title("🧺 Your Cart")

if "cart" not in st.session_state:
    st.session_state.cart = {}

# Show cart items
if st.session_state.cart:
    total = 0
    for item, qty in st.session_state.cart.items():
        price = products[item]
        st.sidebar.write(f"{item} x {qty} = ${price * qty:.2f}")
        total += price * qty

    st.sidebar.write("---")
    st.sidebar.subheader(f"Total: ${total:.2f}")

    if st.sidebar.button("Checkout"):
        st.sidebar.success("Your order has been placed!")
        st.session_state.cart = {}
else:
    st.sidebar.write("Cart is empty")

# ---------------------- PRODUCT LIST ----------------------
st.header("🛍️ Available Products")

cols = st.columns(3)

for idx, (item, price) in enumerate(products.items()):
    col = cols[idx % 3]

    with col:
        st.image("https://picsum.photos/200", caption=item)  # placeholder image
        st.write(f"**${price}**")

        if st.button(f"Add to Cart: {item}"):
            if item not in st.session_state.cart:
                st.session_state.cart[item] = 1
            else:
                st.session_state.cart[item] += 1
            st.success(f"Added {item} to cart.")
