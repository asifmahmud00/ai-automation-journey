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
    },
    {
        "name": "Fatima",
        "issue": "Order",
        "status": "Pending"
    }
]

print("CUSTOMER SUPPORT REPORT")
print("-----------------------")

for customer in customers:
    print("Name:", customer["name"])
    print("Issue:", customer["issue"])
    print("Status:", customer["status"])
    print("-----------------------")

for customer in customers:
    if customer["name"] == "Ali":
        customer["status"] = "Resolved"
        print("Name:", customer["name"])
        print("Issue:", customer["issue"])
        print("Status:", customer["status"])
        print("-----------------------")

count = 0
for customer in customers:
    if customer["status"] == "Pending":
        print("Name:", customer["name"])
        print("Issue:", customer["issue"])
        print("Status:", customer["status"])
        print("-----------------------")
        count = count+1

print("Total Pending:" , count)