import streamlit as st
from src.load_model import load_saved_model
from src.predict import salary_prediction

def indian_format(y_pred):
    salary = int(round(y_pred[0], 2)*1000)
    salary = str(salary)
    if len(salary) < 3:
        return salary
    else:
        temp = salary[-3:]
        salary = salary[:-3]
        while salary:
            temp = salary[-2:]+','+temp
            salary = salary[:-2]
        return temp


model = load_saved_model()
st.title("Salary Prediction App")
experience = st.number_input("Enter the experience", min_value=0, max_value=50, step=1)
if st.button("Predict"):
    experience = float(experience)
    y_pred = salary_prediction(model, experience)
    salary = indian_format(y_pred)
    st.write(f"Predicted Salary: ₹{salary}")