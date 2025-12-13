import streamlit as st
from services.database_manager import DatabaseManager
from services.auth_manager import AuthManager

# Page configuration
st.set_page_config(page_title="Login")

# Initialize database and auth manager
@st.cache_resource
def get_managers():
    """Initialize and cache the database and auth managers."""
    db = DatabaseManager("database/platform.db")
    auth = AuthManager(db)
    return db, auth

db, auth = get_managers()

# Title
st.title("Login")

# Check if user is already logged in
if "current_user" in st.session_state:
    st.success(f"Already logged in as: {st.session_state['current_user']}")
    st.info(f"Role: {st.session_state['current_role']}")
    
    if st.button("Logout"):
        del st.session_state["current_user"]
        del st.session_state["current_role"]
        st.rerun()
else:
    # Login form
    st.subheader("Login to your account")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if not username or not password:
                st.error("Please enter both username and password")
            else:
                # Attempt login using AuthManager
                user = auth.login_user(username, password)
                
                if user is None:
                    st.error("Invalid username or password")
                else:
                    # Store user info in session state
                    st.session_state["current_user"] = user.get_username()
                    st.session_state["current_role"] = user.get_role()
                    st.success(f"Login successful! Welcome, {user.get_username()}")
                    st.rerun()
    
    # Registration section
    st.divider()
    st.subheader("New user? Register here")
    
    with st.form("register_form"):
        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        register_submit = st.form_submit_button("Register")
        
        if register_submit:
            if not new_username or not new_password:
                st.error("Please fill in all fields")
            elif new_password != confirm_password:
                st.error("Passwords do not match")
            else:
                try:
                    auth.register_user(new_username, new_password, role="user")
                    st.success("Registration successful! You can now log in.")
                except Exception as e:
                    st.error(f"Registration failed: {str(e)}")