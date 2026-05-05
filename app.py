import streamlit as st

st.title("BMI Calculator")

st.write("Enter your Hight And Weight to calculate BMI")

height = st.number_input("Enter your height(in meters)",min_value=0.0,step=0.1)
weight = st.number_input("Enter your weight(in KG)",min_value=0.0,step=0.1)

if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        bmi = weight / (height **2)
        st.success(f"Your Bmi Is: {bmi:.2f}")

        # categries
        if bmi < 18.5:
            st.warning("You are underweight")
        elif bmi < 24.9:
            st.success("You are normal weight")
        elif bmi < 29.9:
            st.warning("You are overweight")
        else:
            st.error("You are obese")

    else:
        st.error("Please Enter Valid Value")