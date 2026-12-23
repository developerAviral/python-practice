import streamlit as st
product_price = st.number_input("Enter product price")
discount_percentage = st.slider("Select Discount %",0,50)
final_price = 0
if st.button("Calculate Discount"):
    final_price = product_price - (product_price * discount_percentage/100)
    st.success(
    f"Original Price: {product_price} \n\n"
    f"Discount: {discount_percentage} \n\n"
    f"Final price: {final_price}",
    title="Final Price after Discount ",
    icon="✅"
    )

# Horizontal Table
hor_price_date = {
    "Original Price": [f"{product_price:.2f}"],
    "Discount (%)": [f"{discount_percentage}%"],
    "Final Price": [f"{final_price:.2f}"]
}
st.table(hor_price_date)

# Vertical Table
ver_price_date = {
    "Detail": ["Original Price","Discount (%)","Final Price"],
    "Value": [
        f"{product_price:.2f}",
        f"{discount_percentage}%",
        f"{final_price:.2f}"
    ]
}
st.table(ver_price_date)
