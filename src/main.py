import sqlite3

conn = sqlite3.connect('leaveDb.db')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS employee (
    employee_id TEXT PRIMARY KEY,
    name TEXT,
    email TEXT,
    department TEXT,
    joining_date TEXT,
    password TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS leave_requests (
    leave_id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT,
    start_date TEXT,
    end_date TEXT,
    days INTEGER,
    status TEXT,
    FOREIGN KEY(employee_id) REFERENCES employee(employee_id)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS leave_balance (
    employee_id TEXT PRIMARY KEY,
    balance INTEGER,
    FOREIGN KEY(employee_id) REFERENCES employee(employee_id)
)
""")
conn.commit()

def add_employee():
    employee_id = input("Employee ID: ")
    name = input("Name: ")
    email = input("Email: ")
    department = input("Department: ")
    joining_date = input("Joining Date (YYYY-MM-DD): ")
    password = input("Password: ")
    try:
        cur.execute("INSERT INTO employee VALUES (?, ?, ?, ?, ?, ?)",
                    (employee_id, name, email, department, joining_date, password))
        cur.execute("INSERT INTO leave_balance VALUES (?, ?)", (employee_id, 20))  # Default 20 leaves
        conn.commit()
        print("Employee added successfully")
    except sqlite3.IntegrityError:
        print("Employee ID already exists")

def apply_leave():
    employee_id = input("Employee ID: ")
    start_date = input("Start Date (YYYY-MM-DD): ")
    end_date = input("End Date (YYYY-MM-DD): ")
    days = int(input("Number of Days: "))
    cur.execute("SELECT joining_date FROM employee WHERE employee_id=?", (employee_id,))
    result = cur.fetchone()
    if not result:
        print("Employee not found")
        return
    joining_date = result[0]
    if start_date < joining_date:
        print("Cannot apply for leave before joining date")
        return
    cur.execute("SELECT balance FROM leave_balance WHERE employee_id=?", (employee_id,))
    bal = cur.fetchone()
    if not bal or bal < days:
        print("Insufficient leave balance")
        return
    # Overlap check
    cur.execute("""
        SELECT * FROM leave_requests
        WHERE employee_id=? AND status='Approved'
        AND ((? BETWEEN start_date AND end_date) OR (? BETWEEN start_date AND end_date))
    """, (employee_id, start_date, end_date))
    if cur.fetchone():
        print("Leave request overlaps with existing approved leave")
        return
    cur.execute("INSERT INTO leave_requests (employee_id, start_date, end_date, days, status) VALUES (?, ?, ?, ?, 'Pending')",
                (employee_id, start_date, end_date, days))
    conn.commit()
    print("Leave Applied, pending approval")

def review_leaves():
    cur.execute("SELECT * FROM leave_requests WHERE status='Pending'")
    leaves = cur.fetchall()
    for leave in leaves:
        print(leave)
    leave_id = int(input("Enter leave_id to review: "))
    action = input("Approve/Reject/Skip: ").strip().lower()
    if action == "approve":
        # Deduct balance
        cur.execute("SELECT employee_id, days FROM leave_requests WHERE leave_id=?", (leave_id,))
        eid, days = cur.fetchone()
        cur.execute("UPDATE leave_balance SET balance = balance - ? WHERE employee_id=?", (days, eid))
        cur.execute("UPDATE leave_requests SET status='Approved' WHERE leave_id=?", (leave_id,))
        conn.commit()
        print("Leave approved")
    elif action == "reject":
        cur.execute("UPDATE leave_requests SET status='Rejected' WHERE leave_id=?", (leave_id,))
        conn.commit()
        print("Leave rejected")
    else:
        print("Skipped")

def leave_balance():
    employee_id = input("Employee ID: ")
    cur.execute("SELECT balance FROM leave_balance WHERE employee_id=?", (employee_id,))
    bal = cur.fetchone()
    if bal:
        print(f"Leave balance: {bal[0]}")
    else:
        print("Employee not found")

def main_menu():
    while True:
        print("\n1. Add Employee\n2. Apply for Leave\n3. Review Leaves\n4. Check Leave Balance\n5. Exit")
        choice = input("Your choice: ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            apply_leave()
        elif choice == "3":
            review_leaves()
        elif choice == "4":
            leave_balance()
        elif choice == "5":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main_menu()
    conn.close()
