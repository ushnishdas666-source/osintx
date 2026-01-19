from osintphone.modules import (
    instagram,
    github,
    telegram,
    twitter,
    reddit,
    facebook,
    linkedin
)

from osintphone.core.correlator import correlate
from osintphone.core.confidence import calculate
from osintphone.core.report import show


# 🔹 PLATFORM REGISTRY (DEFINED FIRST)
PLATFORMS = {
    "instagram": instagram.scan,
    "github": github.scan,
    "telegram": telegram.scan,
    "twitter": twitter.scan,
    "reddit": reddit.scan,
    "facebook": facebook.scan,
    "linkedin": linkedin.scan,
}


def analyze(username, platforms, scan_all):
    print(f"\n[+] Target username: {username}\n")

    results = []

    # Decide which platforms to scan
    if scan_all or not platforms:
        selected_platforms = PLATFORMS.keys()
    else:
        selected_platforms = platforms

    for platform in selected_platforms:
        if platform not in PLATFORMS:
            results.append({
                "platform": platform.capitalize(),
                "exists": "Unknown",
                "error": "Platform not supported"
            })
            continue

        print(f"[+] Scanning {platform}...")

        try:
            data = PLATFORMS[platform](username)
            results.append(data)
        except Exception as e:
            results.append({
                "platform": platform.capitalize(),
                "exists": "Error",
                "error": str(e)
            })

    # Correlate profiles
    indicators = correlate(results)

    # Calculate confidence score
    score = calculate(indicators)

    # Show final report
    show(username, results, indicators, score)
