import sqlite3
import hashlib
from pathlib import Path

# Database path
DB_PATH = Path(__file__).parent / "platform.db"


def hash_password(password: str) -> str:
    """Hash a password using SHA256."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_database():
    """Create the database and all necessary tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create security_incidents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create datasets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS datasets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            rows INTEGER NOT NULL,
            source TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create it_tickets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS it_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            assigned_to TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    return conn


def populate_sample_data(conn):
    """Add sample data to the database for testing."""
    cursor = conn.cursor()
    
    # Sample users
    users = [
        ("admin", hash_password("admin123"), "admin"),
        ("alice", hash_password("password123"), "user"),
        ("bob", hash_password("password123"), "user"),
    ]
    
    cursor.executemany(
        "INSERT OR IGNORE INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        users
    )
    
    # Sample security incidents
    incidents = [
        ("Malware Detection", "high", "investigating", "Suspicious executable found on server-03"),
        ("Phishing Attempt", "medium", "open", "Employee reported suspicious email with attachment"),
        ("Unauthorized Access", "critical", "open", "Multiple failed login attempts from unknown IP"),
        ("DDoS Attack", "high", "resolved", "Distributed denial of service attack mitigated"),
        ("Data Breach", "critical", "investigating", "Potential data exfiltration detected"),
        ("SQL Injection", "medium", "resolved", "SQL injection attempt blocked by WAF"),
    ]
    
    cursor.executemany(
        "INSERT INTO security_incidents (incident_type, severity, status, description) VALUES (?, ?, ?, ?)",
        incidents
    )
    
    # Sample datasets
    datasets = [
        ("Customer Data 2024", 52428800, 10000, "CSV Upload"),
        ("Sales Analysis Q1", 10485760, 5000, "API"),
        ("Server Logs", 104857600, 50000, "Database"),
        ("Marketing Campaign Results", 20971520, 8000, "CSV Upload"),
        ("Product Inventory", 5242880, 2500, "Manual Entry"),
    ]
    
    cursor.executemany(
        "INSERT INTO datasets (name, size_bytes, rows, source) VALUES (?, ?, ?, ?)",
        datasets
    )
    
    # Sample IT tickets
    tickets = [
        ("Email server not responding", "urgent", "in progress", "John Doe"),
        ("Printer driver installation needed", "low", "open", "Unassigned"),
        ("VPN connection issues", "high", "open", "Jane Smith"),
        ("Software license renewal", "medium", "closed", "Bob Wilson"),
        ("Password reset request", "low", "closed", "Alice Johnson"),
        ("Network connectivity problem", "high", "in progress", "John Doe"),
        ("Computer won't boot", "urgent", "open", "Unassigned"),
    ]
    
    cursor.executemany(
        "INSERT INTO it_tickets (title, priority, status, assigned_to) VALUES (?, ?, ?, ?)",
        tickets
    )
    
    conn.commit()


def main():
    """Main function to set up the database."""
    print(f"Creating database at: {DB_PATH}")
    
    # Create database and tables
    conn = create_database()
    print("✅ Database tables created successfully")
    
    # Populate with sample data
    populate_sample_data(conn)
    print("✅ Sample data added successfully")
    
    # Verify data
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM security_incidents")
    incident_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM datasets")
    dataset_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM it_tickets")
    ticket_count = cursor.fetchone()[0]
    
    print(f"\n📊 Database Summary:")
    print(f"   Users: {user_count}")
    print(f"   Security Incidents: {incident_count}")
    print(f"   Datasets: {dataset_count}")
    print(f"   IT Tickets: {ticket_count}")
    
    conn.close()
    print("\n✅ Database setup complete!")
    print(f"\n🔐 Default login credentials:")
    print("   Username: admin, Password: admin123")
    print("   Username: alice, Password: password123")


if __name__ == "__main__":
    main()