import requests
import re
from bs4 import BeautifulSoup
from osintphone.utils.regex import EMAIL_REGEX, DISCORD_REGEX

def scan(username):
    url = f"https://www.instagram.com/{username}/"
    headers = {"User-Agent": "Mozilla/5.0"}

    r = requests.get(url, headers=headers, timeout=10)
    if r.status_code != 200:
        return {"platform": "Instagram", "exists": False}

    soup = BeautifulSoup(r.text, "html.parser")
    text = soup.get_text(" ", strip=True)

    emails = list(set(re.findall(EMAIL_REGEX, text)))
    discord = list(set(re.findall(DISCORD_REGEX, text)))

    return {
        "platform": "Instagram",
        "exists": True,
        "username": username,
        "profile_url": url,
        "public_contacts": {
            "emails": emails,
            "discord": discord
        }
    }
