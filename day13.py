import sqlite3

connection = sqlite3.connect("customers.db")

print("Database connected!")


cursor = connection.cursor()

# Table Creation

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    issue TEXT NOT NULL,
    status TEXT NOT NULL
)
""")

print("Customer table created!")

# # Data Insertion

# cursor.execute(
#     "INSERT INTO customers (name, issue, status) VALUES (?, ?, ?)",
#     ("Omar", "Payment", "Pending")
# )

# print("Customer saved!")

# cursor.execute(
#     "INSERT INTO customers (name, issue, status) VALUES (?, ?, ?)",
#     ("Sara", "Payment", "Resolved")
# )
# print("Customer saved!")


# Data Update

cursor.execute(
    "UPDATE customers SET status = ? WHERE name = ?",
    ("Pending","Sara")
)


# Select from table

print("All Customers")

cursor.execute("SELECT * FROM customers")

customers = cursor.fetchall()

for customer in customers:
    print(customer)

# Pending Customers
print("Pending Customers")

cursor.execute("SELECT * FROM customers where status = ?", ("Pending",))

pendingCustomers = cursor.fetchall()

for pCus in pendingCustomers:
    print(pCus)

# Total Count
print("Total Count")

cursor.execute("SELECT COUNT(*) FROM customers")

countAll = cursor.fetchone()[0]

print("Total: ", countAll)

connection.commit()
connection.close()