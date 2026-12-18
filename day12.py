import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url, timeout=10)

print("Status:", response.status_code)

if response.status_code in [200, 202, 204]:
    print("Delete request successful!")
else:
    print("Delete request failed.")