"""
Symptom checker and health tracking component
"""
import streamlit as st
import pandas as pd
from datetime import datetime

CARDIAC_SYMPTOMS = {
    "Critical": {
        "symptoms": [
            "Severe chest pain or pressure",
            "Shortness of breath at rest",
            "Loss of consciousness",
            "Severe palpitations",
            "Sudden severe back/jaw pain"
        ],
        "action": "CALL EMERGENCY (911) IMMEDIATELY"
    },
    "Urgent": {
        "symptoms": [
            "Chest pain with exertion",
            "Persistent chest discomfort",
            "Shortness of breath with activity",
            "Dizziness or lightheadedness",
            "Unusual fatigue",
            "Irregular heartbeat"
        ],
        "action": "Contact your doctor today or visit urgent care"
    },
    "Monitor": {
        "symptoms": [
            "Mild chest discomfort",
            "Occasional shortness of breath",
            "Mild palpitations",
            "Swollen ankles or feet",
            "Unusual sweating",
            "Sleep disturbances"
        ],
        "action": "Monitor symptoms and schedule doctor appointment"
    }
}

def render_symptom_checker():
    """Render symptom checker section"""
    st.markdown("### Cardiac Symptom Checker")
    
    st.markdown("""
    Select any symptoms you're currently experiencing:
    """)
    
    symptoms_reported = []
    severity_found = None
    
    # Display symptoms in collapsible sections
    for severity, data in CARDIAC_SYMPTOMS.items():
        with st.expander(f"{severity} Symptoms", expanded=(severity == "Critical")):
            for symptom in data["symptoms"]:
                if st.checkbox(symptom, key=f"symptom_{symptom}"):
                    symptoms_reported.append(symptom)
                    if severity_found is None or (severity == "Critical"):
                        severity_found = severity
                    elif severity == "Urgent" and severity_found != "Critical":
                        severity_found = severity
    
    # Show results
    if symptoms_reported:
        st.markdown("---")
        
        # Find the highest severity
        if any(s in CARDIAC_SYMPTOMS["Critical"]["symptoms"] for s in symptoms_reported):
            severity_found = "Critical"
        elif any(s in CARDIAC_SYMPTOMS["Urgent"]["symptoms"] for s in symptoms_reported):
            severity_found = "Urgent"
        else:
            severity_found = "Monitor"
        
        # Display alert based on severity
        alert_data = CARDIAC_SYMPTOMS[severity_found]
        
        if severity_found == "Critical":
            st.error(f"### {alert_data['action']}")
            st.error("""
            **Symptoms reported:**
            - Potential cardiac emergency
            - Requires immediate medical attention
            """)
        elif severity_found == "Urgent":
            st.warning(f"### {alert_data['action']}")
            st.warning(f"""
            **Symptoms reported:** {len(symptoms_reported)}
            
            These symptoms suggest you need medical evaluation today.
            """)
        else:
            st.info(f"### {alert_data['action']}")
            st.info(f"""
            **Symptoms reported:** {len(symptoms_reported)}
            
            Keep track of these symptoms and consult your doctor.
            """)
    else:
        st.success("No critical symptoms reported")

def render_health_tracker():
    """Render health tracking section"""
    st.markdown("### Personal Health Tracker")
    
    if 'health_records' not in st.session_state:
        st.session_state.health_records = []
    
    # Create tabs for tracking
    track_tab1, track_tab2, track_tab3 = st.tabs(["Log Health Metrics", "View History", "Health Trends"])
    
    with track_tab1:
        st.markdown("#### Log Your Daily Health Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            blood_pressure_systolic = st.number_input(
                "Systolic Blood Pressure (mmHg)",
                min_value=80,
                max_value=200,
                value=120,
                step=1
            )
            blood_pressure_diastolic = st.number_input(
                "Diastolic Blood Pressure (mmHg)",
                min_value=40,
                max_value=120,
                value=80,
                step=1
            )
            heart_rate = st.number_input(
                "Resting Heart Rate (bpm)",
                min_value=40,
                max_value=150,
                value=70,
                step=1
            )
        
        with col2:
            weight = st.number_input(
                "Weight (kg)",
                min_value=30.0,
                max_value=200.0,
                value=70.0,
                step=0.1
            )
            cholesterol = st.number_input(
                "Total Cholesterol (mg/dL)",
                min_value = 0,
                max_value=400,
                value=200,
                step=1
            )
            blood_glucose = st.number_input(
                "Fasting Blood Glucose (mg/dL)",
                min_value=70,
                max_value=250,
                value=100,
                step=1
            )
        
        # Additional notes
        notes = st.text_area("Additional Notes (optional)", height=100)
        
        # Calculate BMI
        height = st.number_input(
            "Height (cm)",
            min_value=140.0,
            max_value=220.0,
            value=170.0,
            step=0.1
        )
        
        if st.button("Save Health Record"):
            record = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "systolic_bp": blood_pressure_systolic,
                "diastolic_bp": blood_pressure_diastolic,
                "heart_rate": heart_rate,
                "weight": weight,
                "cholesterol": cholesterol,
                "blood_glucose": blood_glucose,
                "height": height,
                "bmi": weight / ((height/100)**2),
                "notes": notes
            }
            st.session_state.health_records.append(record)
            st.success("Health record saved successfully!")
            st.balloons()
    
    with track_tab2:
        st.markdown("#### Your Health History")
        
        if st.session_state.health_records:
            df = pd.DataFrame(st.session_state.health_records)
            
            # Display table
            st.dataframe(
                df[["date", "systolic_bp", "diastolic_bp", "heart_rate", "weight", "bmi", "cholesterol"]],
                use_container_width=True
            )
            
            # Download history
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download Health History (CSV)",
                data=csv,
                file_name=f"health_history_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No health records yet. Log your first metrics in the 'Log Health Metrics' tab.")
    
    with track_tab3:
        st.markdown("#### Health Trends Analysis")
        
        if len(st.session_state.health_records) > 1:
            df = pd.DataFrame(st.session_state.health_records)
            df['date'] = pd.to_datetime(df['date'])
            
            # Blood Pressure Trend
            st.markdown("##### Blood Pressure Trend")
            col1, col2 = st.columns(2)
            
            with col1:
                st.line_chart(df.set_index('date')[['systolic_bp']], use_container_width=True)
            
            with col2:
                st.line_chart(df.set_index('date')[['diastolic_bp']], use_container_width=True)
            
            # Heart Rate Trend
            st.markdown("##### Resting Heart Rate Trend")
            st.line_chart(df.set_index('date')[['heart_rate']], use_container_width=True)
            
            # Weight & BMI Trend
            st.markdown("##### Weight & BMI Trend")
            col1, col2 = st.columns(2)
            
            with col1:
                st.line_chart(df.set_index('date')[['weight']], use_container_width=True)
            
            with col2:
                st.line_chart(df.set_index('date')[['bmi']], use_container_width=True)
            
            # Cholesterol Trend
            st.markdown("##### Cholesterol Trend")
            st.line_chart(df.set_index('date')[['cholesterol']], use_container_width=True)
            
            # Summary Statistics
            st.markdown("##### Summary Statistics")
            summary_col1, summary_col2, summary_col3, summary_col4 = st.columns(4)
            
            with summary_col1:
                avg_systolic = df['systolic_bp'].mean()
                st.metric("Avg Systolic BP", f"{avg_systolic:.0f} mmHg")
            
            with summary_col2:
                avg_heart_rate = df['heart_rate'].mean()
                st.metric("Avg Heart Rate", f"{avg_heart_rate:.0f} bpm")
            
            with summary_col3:
                avg_weight = df['weight'].mean()
                st.metric("Avg Weight", f"{avg_weight:.1f} kg")
            
            with summary_col4:
                avg_cholesterol = df['cholesterol'].mean()
                st.metric("Avg Cholesterol", f"{avg_cholesterol:.0f} mg/dL")
        
        else:
            st.info("You need at least 2 records to see trends. Log more health metrics!")

def render_doctor_consultation():
    """Render doctor consultation report generator"""
    st.markdown("### Doctor Consultation Report")
    
    st.markdown("""
    Generate a comprehensive health report to share with your healthcare provider.
    """)
    
    if st.session_state.get('last_prediction'):
        prediction = st.session_state.last_prediction
        
        report_content = f"""
        HEART HEALTH ASSESSMENT REPORT
        ==============================
        Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        
        PREDICTION RESULTS
        ------------------
        Risk Assessment: {prediction.get('confidence_level', 'N/A')}
        Heart Disease Risk: {'YES' if prediction.get('prediction') == 1 else 'NO'}
        Confidence Level: {prediction.get('confidence', 0):.1%}
        
        PATIENT METRICS
        ---------------
        """
        
        if 'input_features' in prediction:
            for key, value in prediction['input_features'].items():
                report_content += f"\n{key.upper()}: {value}"
        
        report_content += f"""
        
        RECOMMENDATIONS
        ----------------
        - Consult with a cardiologist for further evaluation
        - Follow the provided diet plan strictly
        - Maintain regular exercise routine
        - Monitor health metrics daily
        - Attend follow-up appointments as scheduled
        
        DISCLAIMER
        ----------
        This report is generated by an AI system and should be reviewed by a qualified 
        healthcare provider. It is not a substitute for professional medical diagnosis.
        """
        
        st.text_area("Report Content", report_content, height=300)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.download_button(
                label="Download Report",
                data=report_content,
                file_name=f"heart_health_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        
        with col2:
            st.info("Share this report with your doctor during your next appointment")
    
    else:
        st.info("Complete a heart health assessment first to generate a report for your doctor.")
