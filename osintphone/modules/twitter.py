import requests

def scan(username):
    url = f"https://twitter.com/{username}"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200 and "This account doesn’t exist" not in r.text:
            return {
                "platform": "Twitter/X",
                "exists": True,
                "username": username,
                "profile_url": url
            }
        return {"platform": "Twitter/X", "exists": False}
    except requests.exceptions.RequestException:
        return {
            "platform": "Twitter/X",
            "exists": "Unknown",
            "error": "Blocked or rate-limited"
        }
