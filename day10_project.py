import requests

def get_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        user = response.json()

        if not isinstance(user, dict):
            print("Unexpected API response format.")
            return

        address = user["address"]

        full_address = (
            address["street"] + ", "
            + address["suite"] + ", "
            + address["city"] + ", "
            + address["zipcode"]
        )

       

        print("\n===== USER INFORMATION =====")
        print("ID:", user["id"])
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("Username:", user["username"])
        print("Phone:", user["phone"])
        print("Website:", user["website"])
        # print("City:", user["address"]["city"])
        # print("Street:", user["address"]["street"])
        # print("Zip Code:", user["address"]["zipcode"])
        print("Full Address:", full_address)
        print("Geo Longitude:", user["address"]["geo"]["lng"])
        print("Company:", user["company"]["name"])
        print("Company bs:", user["company"]["bs"])

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)

    except (KeyError, ValueError):
        print("The API returned unexpected data.")


user_id = input("Enter a user ID (1-10): ").strip()

if user_id.isdigit() and 1 <= int(user_id) <= 10:
    get_user(int(user_id))
else:
    print("Please enter a number between 1 and 10.")