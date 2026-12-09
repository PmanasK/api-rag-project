import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://jsonplaceholder.typicode.com/posts"
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY is missing. Add it to your .env file.")


def fetch_posts(limit=5):
    headers = {"Authorization": f"Bearer {API_KEY}"}
    try:
        response = requests.get(
            API_URL, headers=headers, params={"_limit": limit}, timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Error: the request timed out.")
    except requests.exceptions.HTTPError as err:
        print(f"Error: server returned status {err.response.status_code}.")
    except requests.exceptions.RequestException as err:
        print(f"Error: network or data problem: {err}")
    return []


if __name__ == "__main__":
    posts = fetch_posts()
    for post in posts:
        title = post.get("title", "no title")
        body = post.get("body", "no body").replace("\n", " ")
        print(f"{post['id']}: {title}")
        print(f"   {body[:60]}...")