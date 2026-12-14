customers = [
    {
        "name": "Ali",
        "issue": "Payment",
        "status": "Pending"
    },
    {
        "name": "Sara",
        "issue": "Delivery",
        "status": "Resolved"
    },
    {
        "name": "Ahmed",
        "issue": "Refund",
        "status": "Pending"
    }
]

def classify_message(message):
    message = message.lower()

    if "order" in message:
        return "Order"
    elif "price" in message:
        return "Pricing"
    elif "payment" in message:
        return "Payment"
    elif "delivery" in message:
        return "Delivery"
    elif "refund" in message:
        return "Refund"
    elif ("complain" in message
          or "complaint" in message
          or "bad" in message):
        return "Complaint"
    elif "website" in message:
        return "Technical"
    else:
        return "General"

def count_pending(customers):
    count = 0

    for customer in customers:
        if customer["status"] == "Pending":
            count += 1

    return count

def show_customers(customers):
    for customer in customers:
        print("Name:", customer["name"])
        print("Issue:", customer["issue"])
        print("Status:", customer["status"])
        print("-----------------------")



def resolve_customer(name):
    for customer in customers:
        if customer["name"].lower() == name.lower():
            customer["status"] = "Resolved"
            return True

    return False

def check_duplicate_customer(name):
    for customer in customers:
        if customer["name"].lower() == name.lower():
            return True
    return False

def validate_name(name):
    return name.strip() != ""

def validate_message(message):
    return message.strip() != ""

running = True

while running:

    print("\n===== CUSTOMER SUPPORT SYSTEM =====")
    print("1. Add customer")
    print("2. Show customers")
    print("3. Resolve customer")
    print("4. Show pending count")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid option. Please choose 1 to 5.")
        continue

    if choice == "1":

        name = input("Enter customer name: ").strip()

        if not validate_name(name):
            print("Customer name cannot be empty!")

        

        else:

            if check_duplicate_customer(name):
                print("Customer name already exists!")
            else:

                message = input("Enter customer message: ").strip()

                if not validate_message(message):
                    print("Message cannot be empty!")

                else:
                    issue = classify_message(message)

                    new_customer = {
                        "name": name,
                        "issue": issue,
                        "status": "Pending"
                    }

                    customers.append(new_customer)

                    print("Customer added successfully!")
                    print("Detected issue:", issue)

    elif choice == "2":
        show_customers(customers)

    elif choice == "3":
        name = input("Enter customer name to resolve: ").strip()

        if resolve_customer(name):
            print("Customer resolved successfully!")
        else:
            print("Customer not found!")

    elif choice == "4":
        print("Pending requests:", count_pending(customers))

    elif choice == "5":
        running = False
        print("Thank you for using the system!")

    


