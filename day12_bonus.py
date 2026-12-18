import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def get_all_posts():
    try:        
        response = requests.get(BASE_URL, timeout=10)
        response.raise_for_status()

        print("ALL posts:")

        posts = response.json()
        
        if not isinstance(posts, list):
            print("Unexpected response format.")
            return
            
        for post in posts:
            print("ID:", post["id"])
            print("Title:", post["title"])
            print("Body:", post["body"])

        print("Count records:",len(posts))

        print("First 5 posts:")
        for post in posts[:5]:
            print("Title:", post["title"])
        

    except requests.exceptions.RequestException as error:
        print("GET failed:", error)

    except (KeyError, ValueError):
        print("Unexpected response format.")





get_all_posts()

