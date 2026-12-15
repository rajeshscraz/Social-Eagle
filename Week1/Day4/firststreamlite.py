import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, welcome to my first Streamlit app!")
st.header("This is a header")
st.subheader("This is a subheader")
st.text("This is some text.")
st.markdown("This is **markdown** text.")

name = st.text_input("Enter your name:")
st.write(f"Hello, {name}!")

#age = st.slider("Select your age:", 0, 100, 25)
age = st.number_input("Enter your age:", min_value=0, max_value=100, value=25)
st.write(f"You are {age} years old.")


if st.button("Click me!"):
    st.write("You clicked the button!")
else:
    st.write("You haven't clicked the button yet.")