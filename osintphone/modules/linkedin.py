import requests

def scan(username):
    url = f"https://www.linkedin.com/in/{username}"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200 and "profile not found" not in r.text.lower():
            return {
                "platform": "LinkedIn",
                "exists": True,
                "profile_url": url
            }
        return {"platform": "LinkedIn", "exists": False}
    except Exception:
        return {
            "platform": "LinkedIn",
            "exists": "Unknown",
            "error": "Blocked or login required"
        }
