from db import get_connection


class Donor:

    def __init__(self, donor_id, name, age, gender, blood_group, phone, city):
        self.donor_id = donor_id
        self.name = name
        self.age = age
        self.gender = gender
        self.blood_group = blood_group
        self.phone = phone
        self.city = city

    def to_dict(self):
        return {
            "donor_id": self.donor_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "blood_group": self.blood_group,
            "phone": self.phone,
            "city": self.city
        }


def load_donors():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM donors")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    for row in rows:
        row["city"] = row.pop("address", None)

    return rows


def save_donors(donors):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM donors")

    for donor in donors:
        cursor.execute("""
            INSERT INTO donors
            (name, age, gender, blood_group, phone, address)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            donor["name"],
            donor["age"],
            donor["gender"],
            donor["blood_group"],
            donor["phone"],
            donor.get("city", donor.get("address", ""))
        ))

    conn.commit()
    cursor.close()
    conn.close()


def save_donor(donor):
    data = donor.to_dict() if isinstance(donor, Donor) else donor

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO donors
        (name, age, gender, blood_group, phone, address)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        data["name"],
        data["age"],
        data["gender"],
        data["blood_group"],
        data["phone"],
        data.get("city", data.get("address", ""))
    ))

    conn.commit()
    cursor.close()
    conn.close()


def generate_donor_id():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT MAX(donor_id) FROM donors")
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return (result[0] or 0) + 1


def search_donor(keyword):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    search = f"%{keyword}%"

    cursor.execute("""
        SELECT * FROM donors
        WHERE name LIKE %s OR CAST(donor_id AS CHAR) LIKE %s
    """, (search, search))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    for row in rows:
        row["city"] = row.pop("address", None)

    return rows


def update_donor(donor_id, updated_data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE donors
        SET name=%s, age=%s, gender=%s, blood_group=%s,
            phone=%s, address=%s
        WHERE donor_id=%s
    """, (
        updated_data["name"],
        updated_data["age"],
        updated_data["gender"],
        updated_data["blood_group"],
        updated_data["phone"],
        updated_data.get("city", updated_data.get("address", "")),
        donor_id
    ))

    updated = cursor.rowcount > 0

    conn.commit()
    cursor.close()
    conn.close()

    return updated


def delete_donor(donor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM donors WHERE donor_id=%s",
        (donor_id,)
    )

    deleted = cursor.rowcount > 0

    conn.commit()
    cursor.close()
    conn.close()

    return deleted