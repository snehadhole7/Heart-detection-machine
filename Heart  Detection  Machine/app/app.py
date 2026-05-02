"""
Professional Streamlit web application for Heart Disease Detection
Redesigned with modern UI, professional features, and health recommendations
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config.config import CONFIG
from src.models.predict import ModelPredictor
from src.utils.logger import setup_logger
from app.components.homepage import render_homepage
from app.components.diet_recommendations import render_diet_plan, render_health_recommendations, get_diet_plan, get_health_recommendations
from app.components.health_tracking import render_symptom_checker, render_health_tracker, render_doctor_consultation
from app.components.auth import (
    check_authentication, render_login_page, render_registration_page, render_logout_button
)
from app.components.risk_analysis import display_risk_analysis

logger = setup_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="HDDM - Heart Disease Detection Machine",
    page_icon="♥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional pink and white theme CSS
st.markdown("""
<style>
    /* Main background */
    .main {
        background-color: #fafbfc;
    }
    
    /* Header styling */
    h1, h2, h3, h4, h5, h6 {
        color: #d63384;
        font-weight: 600;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: #d63384;
        color: white;
        border-radius: 6px;
        border: none;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #b8248f;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(214, 51, 132, 0.3);
    }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background-color: #fafbfc;
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 4px solid #d63384;
        box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);
    }
    
    /* Alert boxes */
    .stAlert {
        border-radius: 8px;
    }
    
    /* Input fields */
    .stNumberInput, .stSelectbox, .stDateInput {
        border-radius: 6px;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-weight: 600;
        color: #d63384;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
PREDICTOR_LOGIC_VERSION = "clinical-risk-v3"

if (
    'predictor' not in st.session_state
    or st.session_state.get('predictor_logic_version') != PREDICTOR_LOGIC_VERSION
):
    st.session_state.predictor = ModelPredictor()
    st.session_state.predictor_logic_version = PREDICTOR_LOGIC_VERSION

if 'last_prediction' not in st.session_state:
    st.session_state.last_prediction = None

if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []

def create_risk_level_assessment(risk_level, probability_disease):
    """Determine display text from the final risk category."""
    if risk_level == "very_high":
        return "high", "Very High Heart Disease Risk", "error"
    if risk_level == "high":
        return "high", "High Heart Disease Risk", "error"
    if risk_level == "moderate":
        return "moderate", "Moderate Heart Disease Risk", "warning"
    if probability_disease >= 0.65:
        return "high", "High Heart Disease Risk", "error"
    if probability_disease >= 0.35:
        return "moderate", "Moderate Heart Disease Risk", "warning"
    return "low", "Normal / Low Heart Disease Risk", "success"

def create_input_form():
    """Create professional input form for heart disease prediction"""
    st.markdown("## ♥ Your Health Information")
    st.markdown("Please fill in your health details below. If you don't know a value, use an estimate from your last doctor visit.")
    
    st.markdown("### ♥ Basic Information")
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input(
            "Age (years)",
            min_value=20,
            max_value=100,
            value=50,
            step=1,
            help="Your current age"
        )
    
    with col2:
        sex = st.selectbox(
            "Biological Sex",
            options=[0, 1],
            format_func=lambda x: "Female" if x == 0 else "Male",
            help="Your biological sex"
        )
    
    st.markdown("### ♥ Chest & Heart Symptoms")
    col1, col2 = st.columns(2)
    
    with col1:
        cp = st.selectbox(
            "Do you have chest pain?",
            options=[0, 1, 2, 3],
            format_func=lambda x: [
                "No chest pain",
                "Mild chest pain",
                "Moderate chest pain",
                "Severe chest pain"
            ][x],
            help="Type of chest pain (if any)"
        )
    
    with col2:
        exang = st.selectbox(
            "Chest pain during exercise?",
            options=[0, 1],
            format_func=lambda x: "No" if x == 0 else "Yes",
            help="Do you get chest pain when exercising?"
        )
    
    st.markdown("### ♥ Blood Pressure & Cholesterol")
    col1, col2 = st.columns(2)
    
    with col1:
        trestbps = st.slider(
            "Blood Pressure (mmHg)",
            min_value=80,
            max_value=200,
            value=120,
            step=1,
            help="Your resting blood pressure (systolic)"
        )
    
    with col2:
        chol = st.slider(
            "Cholesterol Level (mg/dL)",
            min_value=0,
            max_value=400,
            value=180,
            step=1,
            help="Your total cholesterol level"
        )
    
    st.markdown("### ♥ Heart Function")
    col1, col2 = st.columns(2)
    
    with col1:
        thalach = st.slider(
            "Maximum Heart Rate",
            min_value=0,
            max_value=220,
            value=150,
            step=1,
            help="Highest heart rate you can reach"
        )
    
    with col2:
        oldpeak = st.slider(
            "ST Depression (exercise effect)",
            min_value=0.0,
            max_value=6.2,
            value=0.0,
            step=0.1,
            help="Heart response to exercise"
        )
    
    st.markdown("### ♥ Blood Sugar & Other Tests")
    col1, col2 = st.columns(2)
    
    with col1:
        fbs = st.selectbox(
            "Is your fasting blood sugar over 120?",
            options=[0, 1],
            format_func=lambda x: "No (Normal)" if x == 0 else "Yes (High)",
            help="Fasting blood sugar test result"
        )
    
    with col2:
        restecg = st.selectbox(
            "Heart rhythm test (ECG) results",
            options=[0, 1, 2],
            format_func=lambda x: ["Normal", "Slightly abnormal", "Abnormal"][x],
            help="Resting ECG results"
        )
    
    st.markdown("### ♥ Advanced Medical Tests")
    col1, col2 = st.columns(2)
    
    with col1:
        slope = st.selectbox(
            "Heart response direction",
            options=[0, 1, 2],
            format_func=lambda x: ["Going up", "Flat", "Going down"][x],
            help="Heart's reaction to stress"
        )
    
    with col2:
        ca = st.slider(
            "Major blood vessels with issues",
            min_value=0,
            max_value=4,
            value=0,
            step=1,
            help="Number of affected vessels"
        )
    
    thal = st.selectbox(
        "Blood disorder test result",
        options=[0, 1, 2, 3],
        format_func=lambda x: [
            "Normal",
            "Fixed issue (not moving)",
            "Reversible issue (can improve)",
            "Unknown"
        ][x],
        help="Thalassemia test result"
    )
    
    return {
        'age': age,
        'sex': sex,
        'cp': cp,
        'trestbps': trestbps,
        'chol': chol,
        'fbs': fbs,
        'restecg': restecg,
        'thalach': thalach,
        'exang': exang,
        'oldpeak': oldpeak,
        'slope': slope,
        'ca': ca,
        'thal': thal
    }

def display_prediction_result(prediction_result):
    """Display clear and simple prediction result with recommendations"""
    if prediction_result is None:
        st.error("Error making prediction. Please check your inputs and try again.")
        return
    
    # Determine risk level
    prob_disease = prediction_result.get('probability_disease', 0)
    final_risk_level = prediction_result.get('risk_level', '')
    risk_level_code, risk_label, message_type = create_risk_level_assessment(
        final_risk_level,
        prob_disease
    )
    prediction_result['risk_level'] = final_risk_level or risk_level_code
    prediction_result['risk_label'] = risk_label
    
    st.markdown("---")
    st.markdown("## ♥ Your Assessment Results")
    
    # Main result - Simple and Clear
    confidence = prediction_result['confidence']
    prob_no_disease = prediction_result.get('probability_no_disease', 0)
    
    result_message = f"""
    ### {risk_label}

    **Estimated disease probability: {prob_disease:.1%}**

    **Model confidence: {confidence:.1%}** (how sure the model is about this result)
    """

    if message_type == "error":
        st.error(result_message)
    elif message_type == "warning":
        st.warning(result_message)
    else:
        st.success(result_message)
    
    st.markdown("---")
    
    # Probability visualization
    st.markdown("## Risk Visualization")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure(data=[
            go.Bar(
                x=['Low Risk\n(No Disease)', 'High Risk\n(Heart Disease)'],
                y=[prob_no_disease, prob_disease],
                marker=dict(color=['#06B347', '#d63384']),
                text=[f'{prob_no_disease:.1%}', f'{prob_disease:.1%}'],
                textposition='outside',
            )
        ])
        fig.update_layout(
            yaxis_title="Probability",
            title="Your Heart Health Assessment",
            showlegend=False,
            height=350,
            template="plotly_white"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("""
        ### What This Means
        
        The chart shows the likelihood of you having heart disease based on your health information.
        
        - **Green** = Lower risk
        - **Pink** = Higher risk
        
        The higher the pink bar, the more risk factors you have.
        """)
    
    st.markdown("---")
    
    # Display comprehensive risk analysis
    display_risk_analysis(prediction_result)
    
    # Store in history
    st.session_state.last_prediction = prediction_result
    st.session_state.prediction_history.append(prediction_result)
    
    # Recommendations based on risk level
    st.markdown("## Your Personalized Plan")
    
    st.markdown("""
    Based on your assessment results, we've created a personalized plan for you.
    Click on each section to see more details and recommendations.
    """)
    
    # Show diet plan based on risk
    with st.expander("Your Personalized Diet Plan", expanded=True):
        st.markdown(f"**Based on your {risk_label} status**")
        render_diet_plan(risk_level_code)
    
    # Show health recommendations
    with st.expander("Health & Lifestyle Recommendations", expanded=True):
        st.markdown(f"**Recommended for your {risk_label} status**")
        render_health_recommendations(risk_level_code)
    
    # Important reminder
    st.markdown("---")
    st.warning("""
    ### ♥ Important - Please Read
    
    **This assessment is for educational purposes only.** It is not a medical diagnosis.
    
    **You should:**
    - Schedule an appointment with your doctor or cardiologist
    - Share this assessment with your healthcare provider
    - Follow your doctor's medical advice strictly
    - Never stop or change medications without consulting your doctor
    
    **Call emergency services (911) immediately if you experience:**
    - Severe chest pain
    - Shortness of breath at rest
    - Sudden dizziness or fainting
    - Severe irregular heartbeat
    """)

def render_prediction_page():
    """Render prediction page"""
    st.markdown("# ♥ Heart Disease Risk Assessment")
    
    # Simple instruction box
    st.markdown("""
    <div style='background-color: white; 
                padding: 1.5rem; border-radius: 8px; 
                border-left: 4px solid #d63384;
                margin-bottom: 2rem;
                box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);'>
        <h3 style='color: #d63384; margin-top: 0;'>♥ How This Works</h3>
        <p style='margin: 0.5rem 0; color: #555;'>
            <strong>Step 1:</strong> Fill in your health information below
        </p>
        <p style='margin: 0.5rem 0; color: #555;'>
            <strong>Step 2:</strong> Click "Get Assessment" to analyze your heart health
        </p>
        <p style='margin: 0.5rem 0; color: #555;'>
            <strong>Step 3:</strong> Get personalized recommendations and diet plans
        </p>
        <p style='margin: 0.5rem 0; color: #999; font-size: 14px;'>
            Takes about 2 minutes • Your data is private
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Get patient data
    patient_data = create_input_form()
    
    st.markdown("---")
    
    # Prediction button
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        predict_button = st.button("Get Assessment", use_container_width=True, type="primary")
    
    with col2:
        reset_button = st.button("Reset Form", use_container_width=True)
    
    if reset_button:
        st.rerun()
    
    if predict_button:
        with st.spinner("Analyzing your health metrics..."):
            prediction_result = st.session_state.predictor.predict_single(patient_data)
            display_prediction_result(prediction_result)
    
    st.markdown("---")
    
    # Show history
    if st.checkbox("Show Previous Assessments"):
        if st.session_state.prediction_history:
            st.markdown("### Your Assessment History")
            for i, pred in enumerate(st.session_state.prediction_history[-10:], 1):
                risk_text = pred.get('risk_label', pred.get('confidence_level', 'Unknown Risk'))
                disease_prob = pred.get('probability_disease', 0)
                st.write(f"**Assessment {i}:** {risk_text} (Disease probability: {disease_prob:.1%})")
        else:
            st.info("No previous assessments found yet. Complete your first assessment to see history.")

def render_symptom_page():
    """Render symptom checker page"""
    st.markdown("# ♥ Cardiac Symptom Checker")
    render_symptom_checker()

def render_health_tracking_page():
    """Render health tracking page"""
    st.markdown("# ♥ Health Tracking & Monitoring")
    render_health_tracker()

def render_doctor_report_page():
    """Render doctor consultation report page"""
    st.markdown("# ♥ Doctor Consultation")
    render_doctor_consultation()

def render_about_page():
    """Render about page"""
    st.markdown("# ♥ About HDDM")
    
    st.markdown("""
    ## ♥ HDDM - Heart Disease Detection Machine v2.0
    
    This is a professional-grade artificial intelligence system designed to assess 
    cardiovascular risk based on multiple health metrics.
    
    ### About HDDM
    **Website:** hddm-detection.streamlit.app  
    **Creator:** Sneha  
    **Version:** 2.0  
    **Purpose:** Advanced Cardiac Health Analysis
    
    ### Key Features
    - Advanced Predictions using ensemble machine learning
    - Personalized Health Recommendations tailored to your risk level
    - Diet Planning System with customized meal plans
    - Health Tracking to monitor your progress
    - Doctor Reports ready to share with your healthcare provider
    
    ### Technology
    - **Machine Learning:** Ensemble of Random Forest, Gradient Boosting, and XGBoost
    - **Data Processing:** Advanced preprocessing and feature engineering
    - **Validation:** Cross-validated on thousands of cardiac records
    
    ### Model Accuracy
    - ROC-AUC: 0.964 (Excellent)
    - Precision: High
    - Recall: High
    
    ### Important Disclaimer
    This application is for **educational purposes only** and should **NOT** be used as 
    a substitute for professional medical advice, diagnosis, or treatment. 
    
    Always consult with a qualified healthcare provider for medical concerns.
    
    ### Privacy & Security
    - Your health data is processed locally
    - No data is stored on external servers
    - Your privacy is our top priority
    
    ### Support
    For questions or concerns, please consult your healthcare provider.
    
    ---
    
    **HDDM - Powered by Sneha**  
    Visit: hddm-detection.streamlit.app
    """)

def render_instructions_page():
    """Render instructions page"""
    st.markdown("# ♥ How to Use HDDM")
    
    st.markdown("""
    ## ♥ Getting Started with HDDM
    
    **Website:** hddm-detection.streamlit.app
    
    ### Step 1: Gather Your Health Information
    Before using the assessment tool, you'll need:
    - Your age and sex
    - Recent blood pressure reading
    - Recent cholesterol level
    - Resting heart rate
    - Any chest pain symptoms
    - Blood glucose level
    
    ### Step 2: Take the Assessment
    1. Go to the **"Heart Risk Assessment"** tab
    2. Fill in all your health metrics honestly
    3. Click **"Get Assessment"** button
    4. Review your personalized results
    
    ### Step 3: Review Recommendations
    Based on your results, you'll receive:
    - **Personalized Diet Plan** - specific foods and meals for your risk level
    - **Health Guidelines** - exercise, lifestyle, and monitoring recommendations
    - **Risk Assessment** - understanding your cardiovascular risk
    
    ### Step 4: Track Your Progress
    Use the **"Health Tracking"** section to:
    - Log daily health metrics (BP, heart rate, weight, etc.)
    - Monitor trends over time
    - Track your lifestyle changes
    
    ### Step 5: Share with Your Doctor
    1. Go to **"Doctor Consultation"**
    2. Generate a comprehensive report
    3. Download and print the report
    4. Share with your healthcare provider
    
    ## Health Metrics Explained
    
    **Blood Pressure (mmHg)**
    - Normal: < 120/80
    - Elevated: 120-129/<80
    - Stage 1 Hypertension: 130-139/80-89
    - Stage 2 Hypertension: ≥ 140/90
    
    **Cholesterol (mg/dL)**
    - Desirable: < 200
    - Borderline High: 200-239
    - High: ≥ 240
    
    **Heart Rate (bpm)**
    - Normal Resting: 60-100
    - Athlete: 40-60
    - Elevated: > 100
    
    **Blood Glucose (mg/dL)**
    - Normal Fasting: < 100
    - Prediabetes: 100-125
    - Diabetes: ≥ 126
    
    ## When to Seek Emergency Care
    
    **Call 911 immediately if you experience:**
    - Severe chest pain or pressure
    - Shortness of breath at rest
    - Fainting or loss of consciousness
    - Severe rapid heart rate
    - Sudden severe back or jaw pain
    
    ## Tips for Accurate Results
    
    1. **Use Recent Data** - Use health metrics from the last 1-2 weeks
    2. **Be Honest** - Provide accurate information for better assessment
    3. **Rest for BP/HR** - Sit quietly for 5 minutes before measuring
    4. **Consistent Time** - Take measurements at the same time each day
    5. **Use Accurate Equipment** - Use calibrated BP monitors and scales
    
    ## Next Steps
    
    1. Take your first assessment
    2. Review your personalized recommendations
    3. Start implementing lifestyle changes
    4. Track your progress regularly
    5. Share results with your doctor
    
    ---
    
    **Powered by Sneha**
    """)

def main():
    """Main application"""
    # Check authentication
    check_authentication()
    
    # Sidebar navigation
    st.sidebar.markdown("# HDDM")
    st.sidebar.markdown("**Heart Disease Detection Machine**")
    st.sidebar.markdown("*Powered by Sneha*")
    st.sidebar.markdown("---")
    
    # Check if user is logged in
    if not st.session_state.logged_in:
        # Show login or registration page
        if st.session_state.show_registration:
            render_registration_page()
        else:
            render_login_page()
        return
    
    # Render logout button for logged-in users
    render_logout_button()
    
    # Main navigation
    page = st.sidebar.radio(
        "Navigation",
        [
            "Home",
            "Heart Risk Assessment",
            "Symptom Checker",
            "Health Tracking",
            "Doctor Report",
            "About",
            "Instructions"
        ],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    
    # Display selected page
    if page == "Home":
        render_homepage()
    elif page == "Heart Risk Assessment":
        render_prediction_page()
    elif page == "Symptom Checker":
        render_symptom_page()
    elif page == "Health Tracking":
        render_health_tracking_page()
    elif page == "Doctor Report":
        render_doctor_report_page()
    elif page == "About":
        render_about_page()
    elif page == "Instructions":
        render_instructions_page()
    
    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    ### HDDM Website
    **Visit:** hddm-detection.streamlit.app
    
    ### Disclaimer
    This system is for educational purposes only and is not a substitute for 
    professional medical advice. Always consult with a healthcare provider.
    
    **Version:** 2.0  
    **Accuracy:** Advanced  
    **Last Updated:** 2026
    
    ---
    
    **Powered by Sneha**
    """)

if __name__ == "__main__":
    main()
