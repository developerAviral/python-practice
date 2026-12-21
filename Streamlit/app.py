import streamlit as st
import pandas as pd

st.write("Hello Aviral")
st.title("Hello Streamlit")
st.write("This is my first Streamlit App ")
st.header("This is Header")
st.subheader("This is subheader")
st.text("This is plain text")

## Buttons, Checkboxes and Sliders

if st.button("Click me!"):
    st.write("Button Clicked!")

agree=st.checkbox("I agree")
if agree:
    st.write("You agreed!!")

level=st.slider("Select a level: ", 1, 10, 5)
st.write(f"Selected level: {level}")


##Uploading File
uploaded_file=st.file_uploader("Upload a File", type=["csv","txt"])
if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.write(df.head())
