import hashlib
import requests

def get_image_hash(image_url):
    """
    Download a public profile image and return its hash.
    Returns None if image is inaccessible.
    """
    try:
        r = requests.get(image_url, timeout=10)
        if r.status_code != 200:
            return None
        return hashlib.md5(r.content).hexdigest()
    except Exception:
        return None
