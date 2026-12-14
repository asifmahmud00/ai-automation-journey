import json

# Load existing customer data
try:
    with open("customers.json", "r", encoding="utf-8") as file:
        customers = json.load(file)

except FileNotFoundError:
    customers = []


# Save customer data
def save_customers(customers):
    with open("customers.json", "w", encoding="utf-8") as file:
        json.dump(customers, file, indent=4)


# Add a customer
def add_customer(name, issue):
    new_customer = {
        "name": name,
        "issue": issue,
        "status": "Pending"
    }

    customers.append(new_customer)
    save_customers(customers)

    print("Customer added and saved!")


# Show customers
def show_customers(customers):
    for customer in customers:
        print("Name:", customer["name"])
        print("Issue:", customer["issue"])
        print("Status:", customer["status"])
        print("-------------------")


# Main program
name = input("Enter customer name: ").strip()
issue = input("Enter customer issue: ").strip()

if name and issue:
    add_customer(name, issue)
else:
    print("Name and issue cannot be empty!")

print("\nAll customers:")
show_customers(customers)