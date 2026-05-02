"""
Result display component
"""
import streamlit as st
import plotly.graph_objects as go

def display_prediction(prediction):
    """Display prediction result"""
    if prediction is None:
        st.error("Error: Could not make prediction")
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        disease_status = prediction.get('has_heart_disease', False)
        status_text = "[DISEASE DETECTED]" if disease_status else "[NO DISEASE]"
        st.write(f"**Status**: {status_text}")
    
    with col2:
        confidence = prediction.get('confidence', 0)
        st.write(f"**Confidence**: {confidence:.2%}")
    
    with col3:
        risk_level = prediction.get('confidence_level', 'Unknown')
        st.write(f"**Risk Level**: {risk_level}")

def display_probability_chart(prediction):
    """Display probability chart"""
    if prediction is None:
        return
    
    disease_prob = prediction.get('probability_disease', 0)
    no_disease_prob = prediction.get('probability_no_disease', 0)
    
    fig = go.Figure(data=[
        go.Bar(x=['No Disease', 'Disease'],
               y=[no_disease_prob, disease_prob],
               marker_color=['green', 'red'])
    ])
    
    fig.update_layout(
        title="Heart Disease Probability",
        yaxis_title="Probability",
        showlegend=False,
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
