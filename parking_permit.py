# Parking Permit Manager
# CIS 2368 - Homework 1

import mysql.connector
from creds_parking_permit import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def add_permit():
    print("\n-- Add Parking Permit --")
    fullname = input("Full Name: ")
    studentid = input("Student ID: ")
    vehicleplate = input("Vehicle Plate: ")
    vehiclemake = input("Vehicle Make: ")
    vehiclemodel = input("Vehicle Model: ")
    permittype = input("Permit Type (e.g. Annual, Semester, Daily): ")

    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO parkingpermit (fullname, studentid, vehicleplate, vehiclemake, vehiclemodel, permittype)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (fullname, studentid, vehicleplate, vehiclemake, vehiclemodel, permittype))
        conn.commit()
        print("Parking permit added successfully!")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()

def output_permits():
    print("\n-- All Parking Permits --")
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM parkingpermit")
        rows = cursor.fetchall()
        if not rows:
            print("No permits found.")
        else:
            print(f"{'ID':<5} {'Full Name':<20} {'Student ID':<12} {'Plate':<10} {'Make':<12} {'Model':<12} {'Permit Type'}")
            print("-" * 80)
            for row in rows:
                print(f"{row[0]:<5} {row[1]:<20} {row[2]:<12} {row[3]:<10} {row[4]:<12} {row[5]:<12} {row[6]}")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()

def main():
    while True:
        print("\nMENU")
        print("a - Add parking permit")
        print("o - Output all parking permits info in console")
        print("q - Quit")
        choice = input("\nEnter option: ").strip().lower()
        if choice == 'a':
            add_permit()
        elif choice == 'o':
            output_permits()
        elif choice == 'q':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()