"""
Professional and simple homepage component for HDDM
"""
import streamlit as st

def render_homepage():
    """Render clean and professional homepage"""
    
    # Simplified CSS
    st.markdown("""
    <style>
        .main {
            background-color: #fafbfc;
        }
        h1, h2, h3 {
            color: #d63384;
            font-weight: 600;
            margin-bottom: 1rem;
        }
        .hero-section {
            background-color: white;
            padding: 2.5rem;
            border-radius: 12px;
            border-left: 5px solid #d63384;
            box-shadow: 0 2px 8px rgba(214, 51, 132, 0.1);
            margin-bottom: 2rem;
        }
        .step-box {
            background-color: white;
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1rem 0;
            border-left: 4px solid #d63384;
            box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);
        }
        .feature-box {
            background-color: white;
            padding: 1.5rem;
            border-radius: 8px;
            margin: 0.5rem;
            text-align: center;
            box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);
            border-top: 3px solid #d63384;
        }
        .button-section {
            background-color: #d63384;
            color: white;
            padding: 1.5rem;
            border-radius: 8px;
            text-align: center;
            margin: 2rem 0;
        }
        .footer-info {
            background-color: white;
            padding: 2rem;
            border-radius: 8px;
            text-align: center;
            margin-top: 2rem;
            border-top: 2px solid #d63384;
            box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Hero Section - Simple and Clear
    st.markdown("""
    <div class='hero-section'>
        <h1 style='margin-top: 0;'>♥ HDDM - Heart Disease Detection Machine</h1>
        <p style='font-size: 18px; color: #555; margin: 1rem 0;'>
            <strong>Professional Cardiac Health Analysis</strong>
        </p>
        <p style='color: #666; line-height: 1.6;'>
            Get an instant assessment of your heart health using advanced AI. 
            Answer a few simple questions about your health, and HDDM will analyze your risk level.
        </p>
        <p style='color: #d63384; font-weight: 600; font-size: 16px; margin-top: 1rem;'>
            💡 No medical expertise needed. Just 2 minutes to understand your heart health.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Benefits
    st.markdown("## What You Get")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='feature-box'>
            <h3 style='margin-top: 0; color: #d63384; font-size: 28px;'>♥</h3>
            <h4 style='margin: 0.5rem 0;'>Instant Assessment</h4>
            <p style='margin: 0; color: #666;'>Advanced AI analysis in seconds</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='feature-box'>
            <h3 style='margin-top: 0; color: #d63384; font-size: 28px;'>♥</h3>
            <h4 style='margin: 0.5rem 0;'>Personalized Care</h4>
            <p style='margin: 0; color: #666;'>Diet plans tailored to your needs</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='feature-box'>
            <h3 style='margin-top: 0; color: #d63384; font-size: 28px;'>♥</h3>
            <h4 style='margin: 0.5rem 0;'>Confidential</h4>
            <p style='margin: 0; color: #666;'>Your health data protected</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # How It Works - Simple Steps
    st.markdown("## How to Use HDDM (4 Simple Steps)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='step-box'>
            <h3 style='margin-top: 0;'>Step 1: Gather Your Info</h3>
            <p style='color: #666; margin-bottom: 0;'>Get your health numbers ready:</p>
            <ul style='color: #666; margin: 0.5rem 0;'>
                <li>Age & Sex</li>
                <li>Blood Pressure</li>
                <li>Cholesterol Level</li>
                <li>Heart Rate</li>
            </ul>
            <p style='color: #999; font-size: 14px; margin-bottom: 0;'>Usually on your last doctor visit or at home</p>
        </div>
        
        <div class='step-box'>
            <h3 style='margin-top: 0;'>Step 2: Start Assessment</h3>
            <p style='color: #666; margin: 0;'>Click "Heart Risk Assessment" in the menu</p>
            <p style='color: #666; margin: 0;'>Fill in your health information</p>
            <p style='color: #999; font-size: 14px; margin-bottom: 0;'>Takes about 2 minutes</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='step-box'>
            <h3 style='margin-top: 0;'>Step 3: Get Your Results</h3>
            <p style='color: #666; margin: 0;'>HDDM analyzes your health instantly</p>
            <p style='color: #666; margin: 0;'>See your heart disease risk level</p>
            <p style='color: #999; font-size: 14px; margin-bottom: 0;'>And get personalized recommendations</p>
        </div>
        
        <div class='step-box'>
            <h3 style='margin-top: 0;'>Step 4: Take Action</h3>
            <p style='color: #666; margin: 0;'>Follow personalized diet plans</p>
            <p style='color: #666; margin: 0;'>Track your health progress</p>
            <p style='color: #999; font-size: 14px; margin-bottom: 0;'>Share results with your doctor</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Main Features
    st.markdown("## ♥ HDDM Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **1. Heart Risk Assessment**
        Get your personalized risk score powered by AI
        
        **2. Diet Plans**
        Customized meal suggestions for your health level
        
        **3. Health Tracking**
        Keep track of your health metrics over time
        """)
    
    with col2:
        st.markdown("""
        **4. Symptom Checker**
        Know which symptoms need urgent attention
        
        **5. Doctor Reports**
        Download reports to share with your doctor
        
        **6. Health Tips**
        Expert recommendations for a healthier heart
        """)
    
    st.markdown("---")
    
    # Call to Action
    st.markdown("""
    <div class='button-section'>
        <h2 style='color: white; margin-top: 0;'>♥ Check Your Heart Health Now</h2>
        <p style='color: white; margin: 1rem 0;'>Click "Heart Risk Assessment" in the left menu to get started</p>
        <p style='color: white; font-size: 14px; margin: 0;'>It only takes 2 minutes and completely free</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick FAQ / Info
    st.markdown("## ♥ Important to Know")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Is HDDM Accurate?
        HDDM uses advanced AI trained on thousands of health records. 
        It gives you a good idea of your risk level.
        
        **But:** This is not a doctor. Always talk to your doctor about your health.
        """)
    
    with col2:
        st.markdown("""
        ### Who Should Use HDDM?
        - Adults who want to know their heart health risks
        - People with family history of heart disease
        - Anyone wanting to understand their health better
        - People who want personalized health tips
        """)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div class='footer-info'>
        <h3 style='color: #d63384; margin-top: 0;'>♥ HDDM - Heart Disease Detection Machine</h3>
        <p style='color: #666; margin: 0.5rem 0;'>
            <strong>Website:</strong> HDDM (hddm-detection.streamlit.app)
        </p>
        <p style='color: #666; margin: 0.5rem 0;'>
            <strong>Created by:</strong> Sneha
        </p>
        <p style='color: #999; font-size: 14px; margin-top: 1rem; border-top: 1px solid #e0e0e0; padding-top: 1rem;'>
            Disclaimer: This tool is for educational purposes only. It is NOT a substitute for advice from your doctor. 
            If you have health concerns, please see a healthcare professional.
        </p>
        <p style='color: #d63384; font-weight: 600; margin-top: 1rem; margin-bottom: 0;'>
            Powered by Sneha
        </p>
    </div>
    """, unsafe_allow_html=True)

