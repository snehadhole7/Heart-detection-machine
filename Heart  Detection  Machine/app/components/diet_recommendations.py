"""
Diet plan and health recommendations component
"""
import streamlit as st
import pandas as pd

DIET_PLANS = {
    "low_risk": {
        "name": "Heart Healthy Maintenance Plan",
        "description": "Maintain your excellent cardiovascular health with this balanced diet",
        "daily_calories": "2000-2500",
        "focus": "Prevention and wellness",
        "breakfast": [
            "Oatmeal with berries and almonds",
            "Greek yogurt with granola",
            "Whole wheat toast with avocado",
            "Smoothie with spinach, banana, and protein powder"
        ],
        "lunch": [
            "Grilled salmon with quinoa and vegetables",
            "Chicken breast with brown rice and broccoli",
            "Vegetable stir-fry with tofu",
            "Turkey sandwich on whole wheat with salad"
        ],
        "dinner": [
            "Baked tilapia with sweet potato and asparagus",
            "Lean beef with whole grain pasta and vegetables",
            "Lentil soup with whole grain bread",
            "Grilled chicken with roasted vegetables"
        ],
        "snacks": [
            "Almonds or walnuts",
            "Apple with almond butter",
            "Carrot sticks with hummus",
            "Low-fat cheese with whole grain crackers"
        ],
        "key_nutrients": "High fiber, omega-3 fatty acids, lean proteins, whole grains",
        "avoid": "Saturated fats, processed foods, excess salt, sugary drinks"
    },
    "moderate_risk": {
        "name": "Cardiac Recovery & Management Plan",
        "description": "This plan is designed to reduce your heart disease risk through dietary changes",
        "daily_calories": "1800-2200",
        "focus": "Risk reduction and disease management",
        "breakfast": [
            "Steel-cut oatmeal with berries - high in soluble fiber",
            "Egg white omelet with vegetables",
            "Whole grain cereal with low-fat milk",
            "Oat bran with cinnamon and apples"
        ],
        "lunch": [
            "Grilled fish with roasted vegetables (3 times/week)",
            "Vegetable based soups (minestrone, lentil)",
            "Chicken breast (skinless) with brown rice",
            "Salad with olive oil dressing and legumes"
        ],
        "dinner": [
            "Baked cod with steamed broccoli and brown rice",
            "Bean chili with lean ground turkey",
            "Spaghetti squash with tomato sauce (no meat)",
            "Grilled portobello mushroom burgers"
        ],
        "snacks": [
            "Unsalted nuts (1 ounce)",
            "Fresh fruit",
            "Low-fat plain yogurt",
            "Whole grain crackers (limit to 5-6)"
        ],
        "key_nutrients": "Fiber (25-30g/day), potassium, magnesium, low sodium (under 2300mg)",
        "avoid": "Red meat, full-fat dairy, butter, salt, processed snacks, sugary foods"
    },
    "high_risk": {
        "name": "Therapeutic DASH Diet Plan",
        "description": "Medical-grade diet plan recommended for high cardiovascular risk management",
        "daily_calories": "1600-1800",
        "focus": "Intensive risk reduction and disease reversal",
        "breakfast": [
            "Oatmeal with cinnamon and sliced banana - no added salt or sugar",
            "Smoothie: low-fat yogurt, berries, ground flaxseed",
            "Whole grain toast with low-fat cheese",
            "Scrambled egg whites with vegetables"
        ],
        "lunch": [
            "Grilled fish (salmon/mackerel) 4-5 times/week - omega-3 rich",
            "Lentil or bean based soups",
            "Roasted chicken (white meat, no skin) with sweet potato",
            "Large mixed green salad with vinaigrette"
        ],
        "dinner": [
            "Baked salmon with steamed vegetables (asparagus, green beans)",
            "Vegetable barley soup",
            "Turkey meatballs (96% lean) with whole wheat pasta",
            "Grilled portobello mushroom with brown rice"
        ],
        "snacks": [
            "Raw almonds (1 ounce = 23 nuts)",
            "Fresh berries",
            "Low-fat milk (1%)",
            "Unsalted seeds"
        ],
        "key_nutrients": "Very high fiber, minimal sodium (under 1500mg), potassium 4700mg, magnesium 500mg",
        "avoid": "ALL processed foods, salt, saturated fats, full-fat dairy, red meat, refined grains, sugar",
        "special_instructions": "Consult with a cardiologist before starting this plan. Consider working with a dietitian."
    }
}

HEALTH_RECOMMENDATIONS = {
    "low_risk": {
        "exercise": {
            "recommendation": "Maintain current activity level",
            "details": [
                "• Continue with 150 minutes of moderate aerobic activity per week",
                "• Include 2 muscle-strengthening activities per week",
                "• Examples: brisk walking, cycling, swimming, dancing",
                "• Goal: Keep resting heart rate consistent"
            ]
        },
        "lifestyle": {
            "recommendation": "Preventive measures",
            "details": [
                "• Maintain healthy weight (BMI 18.5-24.9)",
                "• Get 7-9 hours of quality sleep nightly",
                "• Manage stress through meditation or yoga",
                "• Have regular health checkups (annual)"
            ]
        },
        "monitoring": {
            "recommendation": "Routine monitoring",
            "details": [
                "• Blood pressure check annually",
                "• Cholesterol screening every 5 years",
                "• Fasting glucose annually",
                "• Maintain a health diary"
            ]
        }
    },
    "moderate_risk": {
        "exercise": {
            "recommendation": "Increase and maintain activity",
            "details": [
                "• Gradually increase to 150 minutes of moderate aerobic activity weekly",
                "• Add resistance training 2-3 times per week",
                "• Walk for 30 minutes daily",
                "• Monitor heart rate during exercise (60-70% max HR)"
            ]
        },
        "lifestyle": {
            "recommendation": "Active lifestyle changes",
            "details": [
                "• Target weight loss of 5-10% if overweight",
                "• Limit alcohol (men: ≤2 drinks/day, women: ≤1 drink/day)",
                "• If smoker: Complete smoking cessation program",
                "• 8 hours of sleep per night",
                "• Practice stress management: 20 minutes daily meditation"
            ]
        },
        "monitoring": {
            "recommendation": "Enhanced monitoring",
            "details": [
                "• Blood pressure check every 3 months",
                "• Cholesterol screening every 3-6 months",
                "• Fasting glucose every 6 months",
                "• Consider regular ECG (based on doctor's advice)",
                "• Daily blood pressure self-monitoring recommended"
            ]
        }
    },
    "high_risk": {
        "exercise": {
            "recommendation": "Medical supervision recommended",
            "details": [
                "• Start with 10-15 minute walks daily, gradually increase",
                "• Cardiac rehabilitation program (12 weeks)",
                "• Target 150 minutes of moderate activity weekly under supervision",
                "• Heart rate should not exceed 60-70% of max (consult cardio doctor)",
                "• AVOID isometric exercises and heavy lifting initially"
            ]
        },
        "lifestyle": {
            "recommendation": "Intensive lifestyle intervention",
            "details": [
                "• SMOKING CESSATION: immediately or via structured program",
                "• Weight loss target: 10-15% if overweight (under supervision)",
                "• NO alcohol or minimal intake (consult your doctor)",
                "• Sleep 8+ hours per night in dark, cool room",
                "• Daily stress management: meditation/professional counseling",
                "• Consider cardiac rehabilitation support group"
            ]
        },
        "monitoring": {
            "recommendation": "Intensive medical monitoring",
            "details": [
                "• Blood pressure check: twice weekly or daily self-monitoring",
                "• Cholesterol: every month for first 3 months, then quarterly",
                "• Fasting glucose: monthly or as per blood sugar monitoring plan",
                "• Regular ECG and stress tests (follow cardiologist's schedule)",
                "• Keep detailed health logs: diet, exercise, symptoms, BP, weight",
                "• Medication adherence: strict compliance essential"
            ]
        }
    }
}

def get_diet_plan(risk_level):
    """Get diet plan for risk level"""
    if risk_level == "high":
        return DIET_PLANS["high_risk"]
    elif risk_level == "moderate":
        return DIET_PLANS["moderate_risk"]
    else:
        return DIET_PLANS["low_risk"]

def get_health_recommendations(risk_level):
    """Get health recommendations for risk level"""
    if risk_level == "high":
        return HEALTH_RECOMMENDATIONS["high_risk"]
    elif risk_level == "moderate":
        return HEALTH_RECOMMENDATIONS["moderate_risk"]
    else:
        return HEALTH_RECOMMENDATIONS["low_risk"]

def render_diet_plan(risk_level):
    """Render diet plan section"""
    plan = get_diet_plan(risk_level)
    
    st.markdown(f"### {plan['name']}")
    st.markdown(f"**Focus:** {plan['focus']}")
    st.markdown(f"**Daily Calorie Range:** {plan['daily_calories']}")
    
    st.markdown("#### Breakfast Options")
    for option in plan['breakfast']:
        st.markdown(f"• {option}")
    
    st.markdown("#### Lunch Options")
    for option in plan['lunch']:
        st.markdown(f"• {option}")
    
    st.markdown("#### Dinner Options")
    for option in plan['dinner']:
        st.markdown(f"• {option}")
    
    st.markdown("#### Healthy Snacks")
    for option in plan['snacks']:
        st.markdown(f"• {option}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Key Nutrients")
        st.markdown(f"**{plan['key_nutrients']}**")
    
    with col2:
        st.markdown("#### Foods to Avoid")
        st.markdown(f"**{plan['avoid']}**")
    
    if "special_instructions" in plan:
        st.warning(f"**Special Instructions:** {plan['special_instructions']}")

def render_health_recommendations(risk_level):
    """Render health recommendations"""
    recommendations = get_health_recommendations(risk_level)
    
    # Exercise recommendations
    st.markdown("### 💪 Exercise & Physical Activity")
    st.markdown(f"**{recommendations['exercise']['recommendation']}**")
    for detail in recommendations['exercise']['details']:
        st.markdown(detail)
    
    st.markdown("---")
    
    # Lifestyle recommendations
    st.markdown("### 🌟 Lifestyle Changes")
    st.markdown(f"**{recommendations['lifestyle']['recommendation']}**")
    for detail in recommendations['lifestyle']['details']:
        st.markdown(detail)
    
    st.markdown("---")
    
    # Monitoring recommendations
    st.markdown("### Health Monitoring")
    st.markdown(f"**{recommendations['monitoring']['recommendation']}**")
    for detail in recommendations['monitoring']['details']:
        st.markdown(detail)
    
    st.markdown("---")
    
    # Download recommendation card
    st.info("Save these recommendations and share with your healthcare provider!")
