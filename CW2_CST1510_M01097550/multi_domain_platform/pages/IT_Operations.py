"""
IT Operations page - Manage IT support tickets
"""

import streamlit as st
from services.database_manager import DatabaseManager
from models.it_ticket import ITTicket

# Page configuration
st.set_page_config(page_title="IT Operations")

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
st.title("💻 IT Operations Dashboard")
st.write(f"Welcome, {st.session_state['current_user']}")

# Load IT tickets from database
def load_tickets():
    """Load all IT tickets from the database as ITTicket objects."""
    rows = db.fetch_all(
        "SELECT id, title, priority, status, assigned_to FROM it_tickets"
    )
    
    tickets = []
    for row in rows:
        ticket = ITTicket(
            ticket_id=row[0],
            title=row[1],
            priority=row[2],
            status=row[3],
            assigned_to=row[4] if row[4] else "Unassigned"
        )
        tickets.append(ticket)
    
    return tickets

# Display tickets
st.subheader("IT Support Tickets")

try:
    tickets = load_tickets()
    
    if not tickets:
        st.info("No IT tickets found")
    else:
        # Summary statistics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Tickets", len(tickets))
        with col2:
            open_tickets = len([t for t in tickets if t.get_status().lower() == "open"])
            st.metric("Open", open_tickets)
        with col3:
            in_progress = len([t for t in tickets if t.get_status().lower() == "in progress"])
            st.metric("In Progress", in_progress)
        with col4:
            closed = len([t for t in tickets if t.get_status().lower() == "closed"])
            st.metric("Closed", closed)
        
        st.markdown("---")
        
        # Filters
        col1, col2, col3 = st.columns(3)
        with col1:
            priority_filter = st.selectbox(
                "Filter by Priority",
                ["All", "Low", "Medium", "High", "Urgent"]
            )
        with col2:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "Open", "In Progress", "Closed"]
            )
        with col3:
            # Get unique assigned staff
            staff_list = list(set(t.get_assigned_to() for t in tickets))
            staff_filter = st.selectbox("Filter by Staff", ["All"] + staff_list)
        
        # Apply filters
        filtered_tickets = tickets
        if priority_filter != "All":
            filtered_tickets = [t for t in filtered_tickets 
                              if t.get_priority().lower() == priority_filter.lower()]
        if status_filter != "All":
            filtered_tickets = [t for t in filtered_tickets 
                              if t.get_status().lower() == status_filter.lower()]
        if staff_filter != "All":
            filtered_tickets = [t for t in filtered_tickets 
                              if t.get_assigned_to() == staff_filter]
        
        # Display tickets
        st.write(f"Showing {len(filtered_tickets)} ticket(s)")
        
        for ticket in filtered_tickets:
            # Color code by priority
            if ticket.get_priority().lower() == "urgent":
                border_color = "red"
            elif ticket.get_priority().lower() == "high":
                border_color = "orange"
            elif ticket.get_priority().lower() == "medium":
                border_color = "yellow"
            else:
                border_color = "green"
            
            with st.expander(f"Ticket #{ticket.get_id()} - {ticket.get_title()}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Priority:** {ticket.get_priority()}")
                    st.write(f"**Status:** {ticket.get_status()}")
                
                with col2:
                    st.write(f"**Assigned To:** {ticket.get_assigned_to()}")
                
                st.markdown("---")
                
                # Actions
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    # Assign ticket
                    new_staff = st.text_input(
                        "Assign to:",
                        value=ticket.get_assigned_to(),
                        key=f"staff_{ticket.get_id()}"
                    )
                    if st.button("Assign", key=f"assign_btn_{ticket.get_id()}"):
                        db.execute_query(
                            "UPDATE it_tickets SET assigned_to = ? WHERE id = ?",
                            (new_staff, ticket.get_id())
                        )
                        st.success(f"Assigned to {new_staff}")
                        st.rerun()
                
                with col2:
                    # Update status
                    new_status = st.selectbox(
                        "Change Status:",
                        ["Open", "In Progress", "Closed"],
                        index=["Open", "In Progress", "Closed"].index(ticket.get_status()) 
                              if ticket.get_status() in ["Open", "In Progress", "Closed"] else 0,
                        key=f"status_{ticket.get_id()}"
                    )
                    if st.button("Update Status", key=f"status_btn_{ticket.get_id()}"):
                        db.execute_query(
                            "UPDATE it_tickets SET status = ? WHERE id = ?",
                            (new_status, ticket.get_id())
                        )
                        st.success(f"Status updated to {new_status}")
                        st.rerun()
                
                with col3:
                    # Quick close button
                    if ticket.get_status().lower() != "closed":
                        if st.button("Close Ticket", key=f"close_btn_{ticket.get_id()}"):
                            db.execute_query(
                                "UPDATE it_tickets SET status = 'Closed' WHERE id = ?",
                                (ticket.get_id(),)
                            )
                            st.success("Ticket closed")
                            st.rerun()
    
    # Add new ticket section
    st.markdown("---")
    st.subheader("Create New Ticket")
    
    with st.form("create_ticket_form"):
        title = st.text_input("Ticket Title")
        priority = st.selectbox("Priority", ["Low", "Medium", "High", "Urgent"])
        description = st.text_area("Description")
        
        submit = st.form_submit_button("Create Ticket")
        
        if submit:
            if not title:
                st.error("Please enter a ticket title")
            else:
                try:
                    db.execute_query(
                        "INSERT INTO it_tickets (title, priority, status, assigned_to) VALUES (?, ?, ?, ?)",
                        (title, priority, "Open", "Unassigned")
                    )
                    st.success(f"Ticket '{title}' created successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error creating ticket: {str(e)}")

except Exception as e:
    st.error(f"Error loading tickets: {str(e)}")