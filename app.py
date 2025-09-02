import streamlit as st

st.title("My first Streamlit app")
st.header("This is a header")
st.text("Hello, world!")

value=st.slider("Select a value", 0, 100, 50)
st.write("Enter your age below") 
Name=st.text_input("Name", "John Doe")
age=st.number_input("Age", 0, 120, 25)

if st.button("Submit"):
    st.write(f"Name: {Name}")
    st.write(f"Age: {age}")
