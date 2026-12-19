import sqlite3

DB_NAME = "customers.db"


def connect_db():
    connection = sqlite3.connect(DB_NAME)
    return connection

def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        issue TEXT NOT NULL,
        status TEXT NOT NULL
    )
    """)

    connection.commit()
    connection.close()

    print("Database table ready!")

def add_customer():
    name = input("Customer name: ").strip()
    issue = input("Customer issue: ").strip()

    if not name or not issue:
        print("Name and issue cannot be empty!")
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO customers (name, issue, status) VALUES (?, ?, ?)",
        (name, issue, "Pending")
    )

    connection.commit()
    connection.close()

    print("Customer added successfully!")

def show_customers():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers")

    customers = cursor.fetchall()

    if not customers:
        print("No customers found!")

    else:
        for customer in customers:
            print("--------------------")
            print("ID:", customer[0])
            print("Name:", customer[1])
            print("Issue:", customer[2])
            print("Status:", customer[3])

    connection.close()

def search_customer():

    customer_id = input("Customer ID: ").strip()

    if not customer_id.isdigit():
        print("Please enter a valid numeric ID!")
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers where id = ?", (customer_id,))

    customer = cursor.fetchone()

    if not customer:
        print("No customers found!")

    else:        
        print("--------------------")
        print("ID:", customer[0])
        print("Name:", customer[1])
        print("Issue:", customer[2])
        print("Status:", customer[3])

    connection.close()

def count_pending():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM customers WHERE status = ?", ("Pending",))

    count = cursor.fetchone()[0]

    print("Total pending customers:", count)

    connection.close()

def resolve_customer():

    customer_id = input("Customer ID: ").strip()

    if not customer_id.isdigit():
        print("Please enter a valid numeric ID!")
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE customers SET status = ? WHERE id = ?",
        ("Resolved", int(customer_id))
    )

    if cursor.rowcount == 1:
         print("Customer Updated successfully!")
    else:
        print("No customers found! with this ID")

    connection.commit()
    connection.close()

create_table()

running = True

while running:

    print("\n===== CUSTOMER SUPPORT SYSTEM =====")
    print("1. Add customer")
    print("2. Show All Customers")
    print("3. Search Customer")
    print("4. Resolve Customer")
    print("5. Count pending Customers")
    print("6. Exit")

    choice = input("Choose an option: ").strip()

    if choice not in ["1", "2", "3", "4", "5","6"]:
        print("Invalid option. Please choose 1 to 6.")
        continue

    if choice == "1":
        add_customer()

    elif choice == "2":
        show_customers()

    elif choice == "3":
        search_customer()

    elif choice == "4":
       resolve_customer()

    elif choice == "5":
        count_pending()

    elif choice == "6":
        running = False
        print("Thank you for using the system!")

    


