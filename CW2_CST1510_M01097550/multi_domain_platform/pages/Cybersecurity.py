import streamlit as st
from services.database_manager import DatabaseManager
from models.security_incident import SecurityIncident

# Page configuration
st.set_page_config(page_title="Cybersecurity")

# Initialize database manager
@st.cache_resource
def get_db_manager():
    """Initialize and cache the database manager."""
    db = DatabaseManager("database/platform.db")
    return db

db = get_db_manager()

# Check if user is logged in
if "current_user" not in st.session_state:
    st.warning("Please log in to access this page")
    st.stop()

# Title
st.title("Cybersecurity Dashboard")
st.write(f"Welcome, {st.session_state['current_user']}")

# Fetch security incidents from database using OOP approach
def load_incidents():
    """Load all security incidents from the database as SecurityIncident objects."""
    rows = db.fetch_all(
        "SELECT id, incident_type, severity, status, description FROM security_incidents"
    )
    
    incidents = []
    for row in rows:
        incident = SecurityIncident(
            incident_id=row[0],
            incident_type=row[1],
            severity=row[2],
            status=row[3],
            description=row[4],
        )
        incidents.append(incident)
    
    return incidents

# Display incidents
st.subheader("Security Incidents")

try:
    incidents = load_incidents()
    
    if not incidents:
        st.info("No security incidents found")
    else:
        # Filter options
        col1, col2 = st.columns(2)
        with col1:
            severity_filter = st.selectbox(
                "Filter by Severity",
                ["All", "Low", "Medium", "High", "Critical"]
            )
        with col2:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "Open", "Investigating", "Resolved"]
            )
        
        # Apply filters
        filtered_incidents = incidents
        if severity_filter != "All":
            filtered_incidents = [i for i in filtered_incidents 
                                if i.get_severity().lower() == severity_filter.lower()]
        if status_filter != "All":
            filtered_incidents = [i for i in filtered_incidents 
                                if i.get_status().lower() == status_filter.lower()]
        
        # Display incidents
        for incident in filtered_incidents:
            with st.expander(f"Incident #{incident.get_id()} - {incident.get_severity().upper()}"):
                st.write(f"**Type:** {str(incident).split('[')[0].split()[-1]}")
                st.write(f"**Severity Level:** {incident.get_severity_level()}/4")
                st.write(f"**Status:** {incident.get_status()}")
                st.write(f"**Description:** {incident.get_description()}")
                
                # Update status button
                new_status = st.selectbox(
                    "Update Status",
                    ["Open", "Investigating", "Resolved"],
                    key=f"status_{incident.get_id()}"
                )
                if st.button("Update", key=f"btn_{incident.get_id()}"):
                    db.execute_query(
                        "UPDATE security_incidents SET status = ? WHERE id = ?",
                        (new_status, incident.get_id())
                    )
                    st.success(f"Status updated to {new_status}")
                    st.rerun()

except Exception as e:
    st.error(f"Error loading incidents: {str(e)}")