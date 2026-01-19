import requests

def scan(username):
    url = f"https://www.facebook.com/{username}"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200 and "Page Not Found" not in r.text:
            return {
                "platform": "Facebook",
                "exists": True,
                "profile_url": url
            }
        return {"platform": "Facebook", "exists": False}
    except Exception:
        return {
            "platform": "Facebook",
            "exists": "Unknown",
            "error": "Blocked or restricted"
        }
