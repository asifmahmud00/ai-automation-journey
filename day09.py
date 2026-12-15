import json

# Load existing customer data
try:
    with open("customers.json", "r", encoding="utf-8") as file:
        customers = json.load(file)

except FileNotFoundError:
    customers = []



def check_duplicate_customer(name):
    for customer in customers:
        if customer["name"].lower() == name.lower():
            return True

    return False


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


def resolve_customer(name):
    for customer in customers:
        if customer["name"].lower() == name.lower():
            customer["status"] = "Resolved"
            save_customers(customers)
            return True

    return False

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


if not name or not issue:
    print("Name and issue cannot be empty!")

elif check_duplicate_customer(name):
    print("Customer already exists!")

else:
    add_customer(name, issue)



print("\nAll customers:")
show_customers(customers)