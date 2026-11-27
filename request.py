from db import get_connection


class BloodRequest:

    def __init__(self, patient_name, blood_group, units, hospital, contact):
        self.request_id = generate_request_id()
        self.patient_name = patient_name
        self.blood_group = blood_group
        self.units = units
        self.hospital = hospital
        self.contact = contact
        self.status = "Pending"

    def to_dict(self):
        return {
            "request_id": self.request_id,
            "patient_name": self.patient_name,
            "blood_group": self.blood_group,
            "units": self.units,
            "hospital": self.hospital,
            "contact": self.contact,
            "status": self.status
        }


def load_requests():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM blood_requests")
    requests = cursor.fetchall()

    cursor.close()
    conn.close()

    return requests


def save_requests(requests):
    conn = get_connection()
    cursor = conn.cursor()

    for item in requests:
        cursor.execute("""
            INSERT INTO blood_requests
            (request_id, patient_name, blood_group, units, hospital, contact, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            patient_name = VALUES(patient_name),
            blood_group = VALUES(blood_group),
            units = VALUES(units),
            hospital = VALUES(hospital),
            contact = VALUES(contact),
            status = VALUES(status)
        """, (
            item["request_id"],
            item["patient_name"],
            item["blood_group"],
            item["units"],
            item["hospital"],
            item["contact"],
            item["status"]
        ))

    conn.commit()
    cursor.close()
    conn.close()


def generate_request_id():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT request_id FROM blood_requests
        WHERE request_id LIKE 'REQ%'
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    numbers = []

    for row in rows:
        try:
            numbers.append(int(row[0][3:]))
        except (ValueError, TypeError):
            continue

    next_number = max(numbers, default=0) + 1

    return f"REQ{next_number:03d}"


def save_request(request):
    request_data = request.to_dict() if isinstance(request, BloodRequest) else request

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO blood_requests
        (request_id, patient_name, blood_group, units, hospital, contact, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        request_data["request_id"],
        request_data["patient_name"],
        request_data["blood_group"],
        request_data["units"],
        request_data["hospital"],
        request_data["contact"],
        request_data["status"]
    ))

    conn.commit()
    cursor.close()
    conn.close()


def update_request_status(request_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE blood_requests
        SET status = %s
        WHERE request_id = %s
    """, (new_status, request_id))

    updated = cursor.rowcount > 0

    conn.commit()
    cursor.close()
    conn.close()

    return updated