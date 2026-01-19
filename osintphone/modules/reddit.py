import requests

def scan(username):
    url = f"https://www.reddit.com/user/{username}/about.json"
    headers = {"User-Agent": "osint-framework/1.0"}

    try:
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code != 200:
            return {"platform": "Reddit", "exists": False}

        data = r.json().get("data", {})
        return {
            "platform": "Reddit",
            "exists": True,
            "username": username,
            "profile_url": f"https://reddit.com/user/{username}",
            "link_karma": data.get("link_karma"),
            "comment_karma": data.get("comment_karma")
        }
    except Exception:
        return {
            "platform": "Reddit",
            "exists": "Unknown",
            "error": "Blocked or unavailable"
        }
