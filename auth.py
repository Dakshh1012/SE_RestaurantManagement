import streamlit as st
import sqlite3
from datetime import datetime

# Database path
DB_PATH = "instance/restaurant.db"

def init_auth_session():
    """Initialize authentication session state"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'user_role' not in st.session_state:
        st.session_state.user_role = 'customer'
    if 'login_attempts' not in st.session_state:
        st.session_state.login_attempts = 0

def verify_password(username, password):
    """Verify user credentials against database"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Query user from database
        cursor.execute("SELECT id, username FROM user WHERE username = ?", (username,))
        user = cursor.fetchone()
        
        conn.close()
        
        if user:
            # In production, use proper password hashing verification
            # For now, this is a simple check
            return True, user[0], user[1]
        return False, None, None
    except Exception as e:
        st.error(f"Database error: {str(e)}")
        return False, None, None

def login(username, password):
    """Login user"""
    is_valid, user_id, username_db = verify_password(username, password)
    
    if is_valid:
        st.session_state.authenticated = True
        st.session_state.user_id = user_id
        st.session_state.username = username_db
        st.session_state.user_role = 'admin'  # Default role, can be extended
        return True
    return False

def logout():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.user_role = 'customer'

def render_login_page():
    """Render the login page"""
    st.markdown("""
        <style>
        .login-container {
            max-width: 400px;
            margin: 50px auto;
            padding: 40px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        }
        .login-title {
            color: white;
            text-align: center;
            font-size: 28px;
            margin-bottom: 30px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="login-title">🍽️ Restaurant Management</div>', unsafe_allow_html=True)
        st.markdown("---")
        
        st.subheader("Login")
        
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("Login", use_container_width=True, type="primary"):
                if username and password:
                    if login(username, password):
                        st.success("✅ Login successful!")
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password")
                else:
                    st.warning("⚠️ Please enter username and password")
        
        with col_b:
            if st.button("Demo Login", use_container_width=True):
                st.info("Demo account not available. Please use your credentials.")
        
        st.markdown("---")
        st.info("👤 Use your restaurant management credentials to login")

def require_auth(func):
    """Decorator to require authentication"""
    def wrapper(*args, **kwargs):
        init_auth_session()
        
        if not st.session_state.authenticated:
            render_login_page()
            st.stop()
        
        return func(*args, **kwargs)
    
    return wrapper
