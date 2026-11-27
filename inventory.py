from db import get_connection

BLOOD_GROUPS = [
    "A+", "A-", "B+", "B-",
    "AB+", "AB-", "O+", "O-"
]


def load_inventory():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT blood_group, units FROM inventory")
    rows = cursor.fetchall()

    inventory = {group: 0 for group in BLOOD_GROUPS}

    for group, units in rows:
        inventory[group] = units

    cursor.close()
    conn.close()

    return inventory


def save_inventory(inventory):
    conn = get_connection()
    cursor = conn.cursor()

    for group, units in inventory.items():
        cursor.execute("""
            INSERT INTO inventory (blood_group, units)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE units = %s
        """, (group, units, units))

    conn.commit()
    cursor.close()
    conn.close()


def add_blood(group, units):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO inventory (blood_group, units)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE units = units + %s
    """, (group, units, units))

    conn.commit()
    cursor.close()
    conn.close()


def remove_blood(group, units):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE inventory
        SET units = units - %s
        WHERE blood_group = %s AND units >= %s
    """, (units, group, units))

    success = cursor.rowcount > 0

    conn.commit()
    cursor.close()
    conn.close()

    return success