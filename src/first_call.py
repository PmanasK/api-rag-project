import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts(limit=5):
    response = requests.get(API_URL, params={"_limit": limit}, timeout=10)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    posts = fetch_posts()
    for post in posts:
        print(post["id"], post["title"])