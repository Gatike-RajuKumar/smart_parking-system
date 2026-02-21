import mysql.connector
from datetime import datetime

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Raju@123",
    database="smart_parking"
)

cursor = conn.cursor()

# Vehicle Entry
def vehicle_entry():
    vehicle_number = input("Enter Vehicle Number: ")
    vehicle_type = input("Enter Vehicle Type (Car/Bike): ")

    cursor.execute("SELECT slot_id FROM parking_slots WHERE status='Available' LIMIT 1")
    slot = cursor.fetchone()

    if slot:
        slot_id = slot[0]
        entry_time = datetime.now()

        cursor.execute("""
            INSERT INTO vehicles (vehicle_number, vehicle_type, slot_id, entry_time)
            VALUES (%s, %s, %s, %s)
        """, (vehicle_number, vehicle_type, slot_id, entry_time))

        cursor.execute("UPDATE parking_slots SET status='Occupied' WHERE slot_id=%s", (slot_id,))
        conn.commit()

        print(f"Vehicle Parked in Slot {slot_id}")
    else:
        print("No Parking Slots Available")

# Vehicle Exit
def vehicle_exit():
    vehicle_number = input("Enter Vehicle Number: ")

    cursor.execute("""
        SELECT vehicle_id, slot_id, entry_time FROM vehicles
        WHERE vehicle_number=%s AND exit_time IS NULL
    """, (vehicle_number,))
    record = cursor.fetchone()

    if record:
        vehicle_id, slot_id, entry_time = record
        exit_time = datetime.now()
        duration = (exit_time - entry_time).seconds / 3600
        total_fee = round(duration * 20, 2)

        cursor.execute("""
            UPDATE vehicles
            SET exit_time=%s, total_fee=%s
            WHERE vehicle_id=%s
        """, (exit_time, total_fee, vehicle_id))

        cursor.execute("UPDATE parking_slots SET status='Available' WHERE slot_id=%s", (slot_id,))
        conn.commit()

        print(f"Total Fee: ₹{total_fee}")
    else:
        print("Vehicle Not Found")

# Main Menu
while True:
    print("\n--- SMART PARKING SYSTEM ---")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        vehicle_entry()
    elif choice == '2':
        vehicle_exit()
    elif choice == '3':
        break
    else:
        print("Invalid Choice")