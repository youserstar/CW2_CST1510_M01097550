import streamlit as st
from services.database_manager import DatabaseManager
from models.dataset import Dataset

# Page configuration
st.set_page_config(page_title="Data Science")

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
st.title(" Data Science Dashboard")
st.write(f"Welcome, {st.session_state['current_user']}")

# Load datasets from database
def load_datasets():
    """Load all datasets from the database as Dataset objects."""
    rows = db.fetch_all(
        "SELECT id, name, size_bytes, rows, source FROM datasets"
    )
    
    datasets = []
    for row in rows:
        dataset = Dataset(
            dataset_id=row[0],
            name=row[1],
            size_bytes=row[2],
            rows=row[3],
            source=row[4]
        )
        datasets.append(dataset)
    
    return datasets

# Display datasets
st.subheader("Available Datasets")

try:
    datasets = load_datasets()
    
    if not datasets:
        st.info("No datasets found. Upload a dataset to get started!")
    else:
        # Summary statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Datasets", len(datasets))
        with col2:
            total_size = sum(d.calculate_size_mb() for d in datasets)
            st.metric("Total Size", f"{total_size:.2f} MB")
        with col3:
            total_rows = sum(d.get_rows() for d in datasets)
            st.metric("Total Rows", f"{total_rows:,}")
        
        st.markdown("---")
        
        # Filter by source
        sources = list(set(d.get_source() for d in datasets))
        source_filter = st.selectbox("Filter by Source", ["All"] + sources)
        
        # Apply filter
        filtered_datasets = datasets
        if source_filter != "All":
            filtered_datasets = [d for d in datasets if d.get_source() == source_filter]
        
        # Display datasets
        for dataset in filtered_datasets:
            with st.expander(f"📁 {dataset.get_name()}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Dataset ID:** {dataset.get_id()}")
                    st.write(f"**Name:** {dataset.get_name()}")
                    st.write(f"**Source:** {dataset.get_source()}")
                
                with col2:
                    st.write(f"**Size:** {dataset.calculate_size_mb():.2f} MB")
                    st.write(f"**Rows:** {dataset.get_rows():,}")
                
                # Action buttons
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button("Analyze", key=f"analyze_{dataset.get_id()}"):
                        st.info("Analysis feature coming soon!")
                with col2:
                    if st.button("Visualize", key=f"viz_{dataset.get_id()}"):
                        st.info("Visualization feature coming soon!")
                with col3:
                    if st.button("Export", key=f"export_{dataset.get_id()}"):
                        st.info("Export feature coming soon!")
    
    # Add new dataset section
    st.markdown("---")
    st.subheader("Add New Dataset")
    
    with st.form("add_dataset_form"):
        name = st.text_input("Dataset Name")
        size_bytes = st.number_input("Size (bytes)", min_value=0, value=1000000)
        rows = st.number_input("Number of Rows", min_value=0, value=1000)
        source = st.selectbox("Source", ["CSV Upload", "API", "Database", "Manual Entry"])
        
        submit = st.form_submit_button("Add Dataset")
        
        if submit:
            if not name:
                st.error("Please enter a dataset name")
            else:
                try:
                    db.execute_query(
                        "INSERT INTO datasets (name, size_bytes, rows, source) VALUES (?, ?, ?, ?)",
                        (name, size_bytes, rows, source)
                    )
                    st.success(f"Dataset '{name}' added successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error adding dataset: {str(e)}")

except Exception as e:
    st.error(f"Error loading datasets: {str(e)}")