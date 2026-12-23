import streamlit as st

product_name = st.sidebar.text_input("Enter Product Name")
category = st.sidebar.selectbox("Choose Product Category", ("Electronics", "Applicanses", "Mobile"))
price = st.sidebar.number_input("Enter Product Price")

if st.sidebar.button("Add Product"):
    st.sidebar.success(f"Product name: {product_name} \n\n"
                       f"Category: {category} \n\n"
                       f"Price: ${price} \n\n",
                       title="Product added successfully!!")
    st.write(f"Product name: {product_name}")
    st.write(f"Category: {category}")
    st.write(f"Price: ${price}")