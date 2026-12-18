import requests

def send_customer(name, issue):

    url = "https://jsonplaceholder.typicode.com/posts"

    customer_data = {
        "title": f"Customer: {name}",
        "body": f"Issue: {issue}",
        "userId": 1
    }

    try:
        response = requests.post(
            url,
            json=customer_data,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        if not isinstance(result, dict):
            print("Unexpected response format.")
            return

        print("\n===== API RESPONSE =====")
        print("Created ID:", result["id"])
        print("Title:", result["title"])
        print("Body:", result["body"])

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    except (KeyError, ValueError):
        print("Unexpected response format.")


name = input("Customer name: ").strip()
issue = input("Customer issue: ").strip()

confirm = input("Send customer data? (yes/no): ").strip().lower()

if confirm == "yes":
    send_customer(name, issue)
else:
    print("Request cancelled.")