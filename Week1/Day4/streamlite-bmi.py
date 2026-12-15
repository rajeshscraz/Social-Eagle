import streamlit as st
st.title("BMI Calculator")
st.write("This app calculates your Body Mass Index (BMI) based on your weight and height.")

weight = st.number_input("Enter your weight (in kg):", min_value=0.0, value=70.0)
height = st.number_input("Enter your height (in meters):", min_value=0.0, value=1.75)

if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height * height)
        st.write(f"Your BMI is: {bmi:.2f}")
        
        if bmi < 18.5:
            st.write("You are underweight.")
        elif 18.5 <= bmi < 24.9:
            st.write("You have a normal weight.")
        elif 25 <= bmi < 29.9:
            st.write("You are overweight.")
        else:
            st.write("You are obese.")
    else:
        st.write("Height must be greater than zero to calculate BMI.")