import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    user = response.json()

    print("Name:", user["name"])
    print("Email:", user["email"])

except requests.exceptions.Timeout:
    print("The request took too long.")

except requests.exceptions.ConnectionError:
    print("Check your internet connection.")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)