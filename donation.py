from db import get_connection


def load_donations():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM donations")
    donations = cursor.fetchall()

    cursor.close()
    conn.close()

    return donations


def save_donations(donations):

    conn = get_connection()
    cursor = conn.cursor()

    for donation in donations:

        cursor.execute("""
            INSERT INTO donations
            (donation_id, donor_id, donor_name, blood_group, units, status)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            donor_id = VALUES(donor_id),
            donor_name = VALUES(donor_name),
            blood_group = VALUES(blood_group),
            units = VALUES(units),
            status = VALUES(status)
        """, (
            donation["donation_id"],
            donation["donor_id"],
            donation["donor_name"],
            donation["blood_group"],
            donation["units"],
            donation["status"]
        ))

    conn.commit()
    cursor.close()
    conn.close()


def generate_donation_id():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT donation_id FROM donations
        WHERE donation_id LIKE 'DN%'
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    numbers = []

    for row in rows:
        try:
            numbers.append(int(row[0][2:]))
        except (ValueError, TypeError):
            pass

    next_number = max(numbers, default=0) + 1

    return f"DN{next_number:03d}"


def add_donation(donation):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO donations
        (donation_id, donor_id, donor_name, blood_group, units, status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        donation["donation_id"],
        donation["donor_id"],
        donation["donor_name"],
        donation["blood_group"],
        donation["units"],
        donation["status"]
    ))

    conn.commit()
    cursor.close()
    conn.close()


def search_donations(keyword):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    search = f"%{keyword}%"

    cursor.execute("""
        SELECT * FROM donations
        WHERE donation_id LIKE %s
        OR CAST(donor_id AS CHAR) LIKE %s
        OR donor_name LIKE %s
    """, (search, search, search))

    donations = cursor.fetchall()

    cursor.close()
    conn.close()

    return donations


def update_donation_status(donation_id, new_status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE donations
        SET status = %s
        WHERE donation_id = %s
    """, (new_status, donation_id))

    updated = cursor.rowcount > 0

    conn.commit()
    cursor.close()
    conn.close()

    return updated