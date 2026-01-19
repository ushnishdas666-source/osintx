import requests

def scan(username):
    url = f"https://t.me/{username}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        r = requests.get(url, headers=headers, timeout=10)

        if r.status_code != 200:
            return {
                "platform": "Telegram",
                "exists": False,
                "error": "Profile not accessible or blocked"
            }

        return {
            "platform": "Telegram",
            "exists": True,
            "username": username,
            "profile_url": url
        }

    except requests.exceptions.RequestException as e:
        return {
            "platform": "Telegram",
            "exists": "Unknown",
            "error": "Connection blocked by Telegram"
        }
