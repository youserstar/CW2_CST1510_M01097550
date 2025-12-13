import streamlit as st
from services.ai_assistant import AIAssistant

# Page configuration
st.set_page_config(page_title="AI Assistant", layout="wide")

# Check if user is logged in
if "current_user" not in st.session_state:
    st.warning("Please log in to access this page")
    st.stop()

# Title
st.title("🤖 AI Assistant")
st.write(f"Welcome, {st.session_state['current_user']}")

# Initialize AI Assistant in session state
if "ai_assistant" not in st.session_state:
    st.session_state.ai_assistant = AIAssistant()
    st.session_state.chat_history = []

# Sidebar for settings
with st.sidebar:
    st.subheader("AI Settings")
    
    # Domain selection
    domain = st.selectbox(
        "Select Domain",
        ["General", "Cybersecurity", "Data Science", "IT Operations"]
    )
    
    # Set system prompt based on domain
    if domain == "Cybersecurity":
        system_prompt = "You are a cybersecurity expert assistant. Help users with security incidents, threat analysis, and best practices."
    elif domain == "Data Science":
        system_prompt = "You are a data science expert assistant. Help users with data analysis, visualization, and machine learning."
    elif domain == "IT Operations":
        system_prompt = "You are an IT operations expert assistant. Help users with technical support, system administration, and troubleshooting."
    else:
        system_prompt = "You are a helpful assistant for a multi-domain intelligence platform."
    
    st.session_state.ai_assistant.set_system_prompt(system_prompt)
    st.info(f"Mode: {domain}")
    
    # Clear history button
    if st.button("Clear Chat History"):
        st.session_state.ai_assistant.clear_history()
        st.session_state.chat_history = []
        st.rerun()
    
    st.markdown("---")
    st.subheader("Quick Actions")
    
    if domain == "Cybersecurity":
        if st.button("Analyze Threat"):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "What are the common types of cybersecurity threats?"
            })
            response = st.session_state.ai_assistant.send_message(
                "What are the common types of cybersecurity threats?"
            )
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })
            st.rerun()
    
    elif domain == "Data Science":
        if st.button("Data Analysis Tips"):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "What are best practices for data analysis?"
            })
            response = st.session_state.ai_assistant.send_message(
                "What are best practices for data analysis?"
            )
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })
            st.rerun()
    
    elif domain == "IT Operations":
        if st.button("Troubleshooting Guide"):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "What's a systematic approach to troubleshooting IT issues?"
            })
            response = st.session_state.ai_assistant.send_message(
                "What's a systematic approach to troubleshooting IT issues?"
            )
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })
            st.rerun()

# Main chat interface
st.subheader("Chat Interface")

# Display chat history
chat_container = st.container()
with chat_container:
    if not st.session_state.chat_history:
        st.info(" Hello! I'm your AI assistant. How can I help you today?")
    else:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                with st.chat_message("user"):
                    st.write(message["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(message["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Add user message to history
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })
    
    # Get AI response
    with st.spinner("AI is thinking..."):
        response = st.session_state.ai_assistant.send_message(user_input)
    
    # Add assistant response to history
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response
    })
    
    # Rerun to display new messages
    st.rerun()

# Information section
st.markdown("---")
st.subheader("About AI Assistant")
st.write("""
This AI Assistant can help you with:
- **Cybersecurity**: Threat analysis, incident response, security best practices
- **Data Science**: Data analysis, visualization techniques, statistical methods
- **IT Operations**: Troubleshooting, system administration, technical support
- **General**: Any questions about the platform or general assistance
""")