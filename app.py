import streamlit as st

# Set up the title and description
st.title("BMI Calculator")
st.write("Enter your details below to calculate your Body Mass Index (BMI).")

# Create input fields for weight and height
weight = st.number_input("Enter your weight (in kg):", min_value=1.0, step=0.1)
height = st.number_input("Enter your height (in meters):", min_value=0.1, step=0.01)

# Calculate BMI when the button is pressed
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.subheader(f"Your BMI is: {bmi:.2f}")
        
        # Provide the health category
        if bmi < 18.5:
            st.warning("Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            st.success("Category: Normal weight")
        elif 25 <= bmi < 29.9:
            st.info("Category: Overweight")
        else:
            st.error("Category: Obesity")
    else:
        st.error("Height must be greater than zero.")
