import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Multi-Domain Intelligence Platform",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main title and welcome message
st.title("🏠 Multi-Domain Intelligence Platform")
st.markdown("---")

# Welcome section
st.header("Welcome to the Multi-Domain Intelligence Platform")
st.write("""
This platform provides integrated tools and services across multiple domains:
- Cybersecurity: Monitor and manage security incidents
- Data Science: Analyze and visualize datasets
- IT Operations: Track and resolve IT support tickets
- AI Assistant: Get intelligent assistance across all domains
""")

# Check login status
if "current_user" in st.session_state:
    st.success(f" Logged in as: **{st.session_state['current_user']}** (Role: {st.session_state['current_role']})")
    
    # Quick stats or dashboard overview
    st.markdown("---")
    st.subheader("Quick Navigation")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.info("Cybersecurity\n\nMonitor security incidents and threats")
    
    with col2:
        st.info("Data Science\n\nAnalyze datasets and visualizations")
    
    with col3:
        st.info("IT Operations\n\nManage support tickets")
    
    with col4:
        st.info(" AI Assistant\n\nGet intelligent help")
    
    st.markdown("---")
    st.info("<- Use the sidebar to navigate between different sections")
    
else:
    st.warning("!!! You are not logged in. Please log in to access all features.")
    st.info("<- Click on the **Login** page in the sidebar to get started")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Multi-Domain Intelligence Platform v1.0</p>
    <p>Built with Streamlit and Python</p>
</div>
""", unsafe_allow_html=True)