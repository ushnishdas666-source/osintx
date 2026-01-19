import requests

def scan(username):
    url = f"https://api.github.com/users/{username}"
    r = requests.get(url, timeout=10)

    if r.status_code != 200:
        return {"platform": "GitHub", "exists": False}

    d = r.json()

    return {
        "platform": "GitHub",
        "exists": True,
        "username": d.get("login"),
        "name": d.get("name"),
        "bio": d.get("bio"),
        "location": d.get("location"),
        "public_email": d.get("email"),
        "profile_url": d.get("html_url"),
        "public_repos": d.get("public_repos")
    }
