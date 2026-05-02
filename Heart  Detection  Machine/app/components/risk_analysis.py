"""
Risk Analysis Component - Classifies patient data into risk categories
"""
import streamlit as st

def analyze_risk_factors(features_dict):
    """
    Analyze patient data and classify into High, Medium, or Low risk
    
    Args:
        features_dict: Dictionary with patient features
        
    Returns:
        Dictionary with risk classification and detailed analysis
    """
    
    # Extract features
    age = features_dict.get('age', 0)
    sex = features_dict.get('sex', 0)
    cp = features_dict.get('cp', 0)  # chest pain type
    trestbps = features_dict.get('trestbps', 0)  # resting BP
    chol = features_dict.get('chol', 0)  # cholesterol
    fbs = features_dict.get('fbs', 0)  # fasting blood sugar > 120
    restecg = features_dict.get('restecg', 0)  # resting ECG
    thalach = features_dict.get('thalach', 0)  # max heart rate
    exang = features_dict.get('exang', 0)  # exercise induced angina
    oldpeak = features_dict.get('oldpeak', 0)  # ST depression
    slope = features_dict.get('slope', 0)  # ST segment slope
    ca = features_dict.get('ca', 0)  # vessels colored
    thal = features_dict.get('thal', 0)  # thalassemia
    
    risk_factors = []
    risk_score = 0
    
    # ===== CRITICAL RISK FACTORS (High Risk) =====
    critical_factors = []
    
    # Blood Pressure Risk
    if trestbps > 150:
        critical_factors.append(f"[CRITICAL] Very High Blood Pressure: {trestbps} mmHg (Normal: <120)")
        risk_score += 3
    elif trestbps > 130:
        risk_factors.append(f"[WARNING] Elevated Blood Pressure: {trestbps} mmHg")
        risk_score += 1
    
    # Cholesterol Risk
    if chol > 300:
        critical_factors.append(f"[CRITICAL] Very High Cholesterol: {chol} mg/dL (Normal: <200)")
        risk_score += 3
    elif chol > 200:
        risk_factors.append(f"[WARNING] Elevated Cholesterol: {chol} mg/dL")
        risk_score += 1
    
    # Diabetes Risk
    if fbs == 1:
        critical_factors.append("[CRITICAL] Diabetes: Fasting blood sugar > 120 mg/dL")
        risk_score += 3
    
    # Exercise-Induced Angina
    if exang == 1:
        critical_factors.append("[CRITICAL] Exercise-Induced Angina Detected")
        risk_score += 2
    
    # Coronary vessel involvement
    if ca >= 3:
        critical_factors.append(f"[CRITICAL] Multiple Vessel Disease: {ca} vessels affected")
        risk_score += 3
    elif ca == 2:
        critical_factors.append(f"[WARNING] Multiple Vessel Involvement: {ca} vessels affected")
        risk_score += 2
    elif ca == 1:
        risk_factors.append(f"[WARNING] Single Vessel Involvement: {ca} vessel affected")
        risk_score += 1
    
    # Thalassemia Risk (abnormal)
    if thal >= 2:
        critical_factors.append(f"[WARNING] Thalassemia Issue (Type {thal})")
        risk_score += 2
    
    # Severe ST depression
    if oldpeak > 3:
        critical_factors.append(f"[WARNING] Severe ST Depression: {oldpeak} mm (Normal: 0)")
        risk_score += 2
    elif oldpeak > 1:
        risk_factors.append(f"[WARNING] Moderate ST Depression: {oldpeak} mm")
        risk_score += 1
    
    # Chest pain severity
    if cp == 3:
        critical_factors.append("[WARNING] Severe Chest Pain (Asymptomatic)")
        risk_score += 2
    elif cp >= 1:
        risk_factors.append(f"[WARNING] Chest Pain Present (Type {cp})")
        risk_score += 1
    
    # Age Risk
    if age > 65:
        critical_factors.append(f"[WARNING] Advanced Age: {age} years")
        risk_score += 2
    elif age > 55:
        risk_factors.append(f"[WARNING] Age: {age} years (Higher risk age)")
        risk_score += 1
    
    # Abnormal Resting ECG
    if restecg >= 2:
        risk_factors.append(f"[WARNING] Abnormal Resting ECG (Type {restecg})")
        risk_score += 1
    
    # Low maximum heart rate (less exercise capacity)
    if thalach < 90:
        risk_factors.append(f"[WARNING] Low Exercise Capacity: Max HR {thalach} bpm (Normal: >100)")
        risk_score += 1
    
    # Determine overall risk level
    if risk_score >= 8 or len(critical_factors) >= 3:
        risk_level = "HIGH RISK"
        risk_category = "HIGH"
        color = "#FF0000"
        recommendations = [
            "Immediate medical consultation required",
            "Comprehensive cardiac evaluation needed",
            "Consider hospital-based testing",
            "May require ECG, stress test, or coronary angiography",
            "Medication review with cardiologist"
        ]
    elif risk_score >= 4:
        risk_level = "MEDIUM RISK"
        risk_category = "MEDIUM"
        color = "#FFA500"
        recommendations = [
            "Schedule appointment with cardiologist",
            "Further cardiac testing recommended",
            "Lifestyle modifications important",
            "Regular blood pressure and cholesterol monitoring",
            "Consult about exercise program"
        ]
    else:
        risk_level = "LOW RISK"
        risk_category = "LOW"
        color = "#00B050"
        recommendations = [
            "Maintain healthy lifestyle",
            "Regular exercise (150 min/week)",
            "Heart-healthy diet (low sodium, low saturated fat)",
            "Regular health check-ups annually",
            "Monitor blood pressure and cholesterol"
        ]
    
    return {
        'risk_level': risk_level,
        'risk_category': risk_category,
        'risk_score': risk_score,
        'color': color,
        'critical_factors': critical_factors,
        'risk_factors': risk_factors,
        'recommendations': recommendations,
        'total_factors': len(critical_factors) + len(risk_factors)
    }


def display_risk_analysis(features_dict):
    """
    Display risk analysis in Streamlit UI
    
    Args:
        features_dict: Dictionary with patient features
    """
    analysis = analyze_risk_factors(features_dict)
    
    # Main risk level display
    st.markdown("---")
    st.markdown("### 🔍 Risk Analysis Summary")
    
    # Large risk level indicator
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; border-radius: 10px; background-color: {analysis['color']}; color: white;">
            <h2 style="margin: 0;">{analysis['risk_level']}</h2>
            <p style="margin: 5px 0;">Risk Score: {analysis['risk_score']}/12</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Risk factors breakdown
    if analysis['critical_factors']:
        st.markdown("#### 🚨 Critical Risk Factors:")
        for factor in analysis['critical_factors']:
            st.markdown(f"- {factor}")
    
    if analysis['risk_factors']:
        st.markdown("#### ⚠️ Risk Factors:")
        for factor in analysis['risk_factors']:
            st.markdown(f"- {factor}")
    
    # Recommendations based on risk level
    st.markdown("#### 💡 Recommendations:")
    for rec in analysis['recommendations']:
        st.markdown(f"- {rec}")
    
    # Risk factor metrics
    st.markdown("#### 📊 Patient Metrics:")
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    age = features_dict.get('age', 0)
    trestbps = features_dict.get('trestbps', 0)
    chol = features_dict.get('chol', 0)
    thalach = features_dict.get('thalach', 0)
    
    with metric_col1:
        st.metric("Age", f"{age} years")
    
    with metric_col2:
        bp_status = "High" if trestbps > 130 else "Normal" if trestbps < 120 else "Elevated"
        st.metric("Blood Pressure", f"{trestbps} mmHg", delta=bp_status)
    
    with metric_col3:
        chol_status = "High" if chol > 200 else "Normal"
        st.metric("Cholesterol", f"{chol} mg/dL", delta=chol_status)
    
    with metric_col4:
        hr_status = "Low" if thalach < 90 else "Normal" if thalach > 100 else "Borderline"
        st.metric("Max Heart Rate", f"{thalach} bpm", delta=hr_status)
    
    st.markdown("---")
    
    # Detailed risk explanation
    with st.expander("📖 Understanding Your Risk Assessment"):
        st.markdown("""
        **HIGH RISK (Score ≥8):**
        - Multiple serious factors present
        - Requires immediate medical attention
        - May have multiple risk factors like high BP, high cholesterol, diabetes, vessel disease
        
        **MEDIUM RISK (Score 4-7):**
        - Some moderate risk factors present
        - Should schedule cardiology consultation
        - Lifestyle modifications recommended
        
        **LOW RISK (Score <4):**
        - Minimal risk factors
        - Maintain healthy lifestyle
        - Continue regular health monitoring
        
        **Key Risk Factors:**
        - High BP: >130 mmHg is elevated; >150 mmHg is dangerous
        - High Cholesterol: >200 mg/dL is elevated; >300 mg/dL is dangerous
        - Diabetes: Increases heart disease risk significantly
        - Exercise-Induced Angina: Indicates reduced coronary blood flow
        - Vessel Disease: Number of vessels affected predicts disease severity
        """)
