from db import get_connection

BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


def setup_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Donors table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            donor_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT,
            gender VARCHAR(20),
            blood_group VARCHAR(10) NOT NULL,
            phone VARCHAR(20),
            address VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Inventory table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            blood_group VARCHAR(10) PRIMARY KEY,
            units INT NOT NULL DEFAULT 0
        )
    """)

    # Blood Requests table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_requests (
            request_id VARCHAR(20) PRIMARY KEY,
            patient_name VARCHAR(100) NOT NULL,
            blood_group VARCHAR(10) NOT NULL,
            units INT NOT NULL,
            hospital VARCHAR(255),
            contact VARCHAR(20),
            status VARCHAR(30) DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Donations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donations (
            donation_id VARCHAR(20) PRIMARY KEY,
            donor_id INT,
            donor_name VARCHAR(100),
            blood_group VARCHAR(10),
            units INT NOT NULL,
            status VARCHAR(30) DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Initialize inventory
    for group in BLOOD_GROUPS:
        cursor.execute("""
            INSERT IGNORE INTO inventory (blood_group, units)
            VALUES (%s, 0)
        """, (group,))

    conn.commit()

    cursor.close()
    conn.close()

    print("Blood Bank database tables created successfully!")


if __name__ == "__main__":
    setup_database()