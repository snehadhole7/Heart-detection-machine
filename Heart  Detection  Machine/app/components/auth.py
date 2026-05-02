"""
Authentication module for user login and registration
"""
import streamlit as st
import json
import os
from pathlib import Path
from datetime import datetime

# File to store user credentials
USERS_FILE = Path(__file__).parent.parent.parent / "data" / "users.json"

def load_users():
    """Load users from JSON file"""
    if USERS_FILE.exists():
        try:
            with open(USERS_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_users(users):
    """Save users to JSON file"""
    USERS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    """Simple password hashing (for demo purposes)"""
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed):
    """Verify password"""
    return hash_password(password) == hashed

def register_user(username, email, password):
    """Register a new user"""
    users = load_users()
    
    # Check if email already exists
    for user_data in users.values():
        if user_data['email'].lower() == email.lower():
            return False, "Email already registered"
    
    # Check if username already exists
    if username in users:
        return False, "Username already taken"
    
    # Add new user
    users[username] = {
        'email': email.lower(),
        'password': hash_password(password),
        'created_at': datetime.now().isoformat(),
        'assessments': []
    }
    
    save_users(users)
    return True, "Registration successful! Please log in."

def login_user(email, password):
    """Verify user login"""
    users = load_users()
    
    # Find user by email
    for username, user_data in users.items():
        if user_data['email'].lower() == email.lower():
            if verify_password(password, user_data['password']):
                return True, username
            else:
                return False, "Incorrect password"
    
    return False, "Email not registered"

def render_login_page():
    """Render login page"""
    st.markdown("# ♥ Login to HDDM")
    
    st.markdown("""
    <div style='background-color: white; 
                padding: 2rem; border-radius: 8px; 
                border-left: 4px solid #d63384;
                box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);'>
        <h3 style='color: #d63384; margin-top: 0;'>Welcome Back!</h3>
        <p style='color: #555;'>
            Sign in to access your heart health assessments and personalized recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Login")
        
        email = st.text_input("📧 Email Address", placeholder="your@email.com")
        password = st.text_input("🔐 Password", type="password", placeholder="Enter your password")
        
        col1, col2 = st.columns(2)
        
        with col1:
            login_button = st.button("Login", use_container_width=True, type="primary")
        
        with col2:
            register_button = st.button("Create Account", use_container_width=True)
        
        st.markdown("---")
        
        if login_button:
            if not email or not password:
                st.error("Please enter both email and password")
            else:
                success, result = login_user(email, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.username = result
                    st.session_state.user_email = email
                    st.success(f"Welcome back, {result}! 🎉")
                    st.rerun()
                else:
                    st.error(result)
        
        if register_button:
            st.session_state.show_registration = True
            st.rerun()

def render_registration_page():
    """Render registration page"""
    st.markdown("# ♥ Create Your HDDM Account")
    
    st.markdown("""
    <div style='background-color: white; 
                padding: 2rem; border-radius: 8px; 
                border-left: 4px solid #d63384;
                box-shadow: 0 2px 8px rgba(214, 51, 132, 0.08);'>
        <h3 style='color: #d63384; margin-top: 0;'>Join HDDM Today!</h3>
        <p style='color: #555;'>
            Create an account to save your assessments and track your heart health journey.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Registration")
        
        username = st.text_input("👤 Username", placeholder="Choose a username")
        email = st.text_input("📧 Email Address", placeholder="your@email.com")
        password = st.text_input("🔐 Password", type="password", placeholder="Enter a password")
        confirm_password = st.text_input("🔐 Confirm Password", type="password", placeholder="Confirm your password")
        
        st.info("💡 **Tip:** For demo purposes, you can use password: `12345`")
        
        col1, col2 = st.columns(2)
        
        with col1:
            register_button = st.button("Create Account", use_container_width=True, type="primary")
        
        with col2:
            back_button = st.button("Back to Login", use_container_width=True)
        
        st.markdown("---")
        
        if register_button:
            if not username or not email or not password:
                st.error("Please fill in all fields")
            elif password != confirm_password:
                st.error("Passwords do not match")
            elif len(password) < 4:
                st.error("Password must be at least 4 characters")
            else:
                success, message = register_user(username, email, password)
                if success:
                    st.success(message)
                    st.session_state.show_registration = False
                    st.rerun()
                else:
                    st.error(message)
        
        if back_button:
            st.session_state.show_registration = False
            st.rerun()

def render_logout_button():
    """Render logout button in sidebar"""
    if st.session_state.logged_in:
        st.sidebar.markdown("---")
        col1, col2 = st.sidebar.columns([3, 1])
        
        with col1:
            st.sidebar.write(f"👤 {st.session_state.username}")
            st.sidebar.caption(st.session_state.user_email)
        
        with col2:
            if st.sidebar.button("🚪 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.username = None
                st.session_state.user_email = None
                st.session_state.show_registration = False
                st.rerun()

def check_authentication():
    """Check if user is authenticated"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    if 'username' not in st.session_state:
        st.session_state.username = None
    
    if 'user_email' not in st.session_state:
        st.session_state.user_email = None
    
    if 'show_registration' not in st.session_state:
        st.session_state.show_registration = False
    
    return st.session_state.logged_in
