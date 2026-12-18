import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def get_post(post_id):
    try:
        response = requests.get(
            f"{BASE_URL}/{post_id}",
            timeout=10
        )

        response.raise_for_status()

        post = response.json()

        print("\nPOST INFORMATION")
        print("ID:", post["id"])
        print("Title:", post["title"])
        print("Body:", post["body"])

    except requests.exceptions.RequestException as error:
        print("GET failed:", error)

    except (KeyError, ValueError):
        print("Unexpected response format.")


def create_post(title, body):
    data = {
        "title": title,
        "body": body,
        "userId": 1
    }

    try:
        response = requests.post(
            BASE_URL,
            json=data,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        if not isinstance(result, dict):
            print("Unexpected response format.")
            return

        print("Created INFORMATION")
        print("Created ID:", result["id"])
        print("Title:", result["title"])
        print("Body:", result["body"])

    except requests.exceptions.RequestException as error:
        print("POST failed:", error)


def update_post(post_id, title, body):
    data = {
        "title": title,
        "body": body,
        "userId": 1
    }

    try:
        response = requests.put(
            f"{BASE_URL}/{post_id}",
            json=data,
            timeout=10
        )

        response.raise_for_status()

        print("Updated:", response.json())


    except requests.exceptions.RequestException as error:
        print("PUT failed:", error)


def patch_post(post_id, title):
    data = {"title": title}

    try:
        response = requests.patch(
            f"{BASE_URL}/{post_id}",
            json=data,
            timeout=10
        )

        response.raise_for_status()

        print("Updated:", response.json())

    except requests.exceptions.RequestException as error:
        print("PATCH failed:", error)


def delete_post(post_id):
    try:
        response = requests.delete(
            f"{BASE_URL}/{post_id}",
            timeout=10
        )

        response.raise_for_status()

        if response.status_code == 204:
            print("Delete successful. No response body.")

        else:
            print("Delete request successful!")
            print("Response:", response.text)

    except requests.exceptions.RequestException as error:
        print("DELETE failed:", error)

# Test the functions
get_post(1)

create_post(
    "Customer Support",
    "New payment issue"
)

update_post(
    1,
    "Updated Customer",
    "Payment issue reviewed"
)

patch_post(
    1,
    "Payment issue resolved"
)

delete_post(1)