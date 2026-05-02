"""
Input form component
"""
import streamlit as st

def render_patient_form():
    """Render patient input form"""
    st.markdown("### Enter Patient Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", min_value=0, max_value=120, value=50)
        sex = st.radio("Sex", ["Male", "Female"])
        cp = st.selectbox("Chest Pain Type", ["Typical Angina", "Atypical Angina", "Non-anginal", "Asymptomatic"])
    
    with col2:
        blood_pressure = st.number_input("Blood Pressure (systolic)", min_value=50, max_value=250, value=120)
        cholesterol = st.number_input("Cholesterol", min_value=0, max_value=600, value=200)
        heart_rate = st.number_input("Max Heart Rate", min_value=50, max_value=250, value=150)
    
    return {
        'age': age,
        'sex': 1 if sex == 'Male' else 0,
        'cp': {'Typical Angina': 0, 'Atypical Angina': 1, 'Non-anginal': 2, 'Asymptomatic': 3}[cp],
        'trestbps': blood_pressure,
        'chol': cholesterol,
        'thalach': heart_rate
    }
