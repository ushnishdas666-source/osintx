def correlate(results):
    indicators = []
    links = []
    image_hashes = {}

    # Collect usernames
    usernames = [r.get("username") for r in results if r.get("username")]
    if len(set(usernames)) > 1:
        indicators.append("Same username used across multiple platforms")

    # Collect profile URLs
    for r in results:
        url = r.get("profile_url")
        if url:
            links.append(url)

    if len(links) > 1:
        indicators.append("Multiple public profiles found")

    # Cross-link detection (bio → other platforms)
    for r in results:
        bio = str(r.get("bio", "")).lower()
        for other in results:
            other_url = other.get("profile_url")
            if other_url and other_url.lower() in bio:
                indicators.append(
                    f"Cross-link detected: {r['platform']} links to {other['platform']}"
                )

    # Profile image hash matching
    for r in results:
        img_hash = r.get("profile_image_hash")
        if img_hash:
            image_hashes.setdefault(img_hash, []).append(r["platform"])

    for h, platforms in image_hashes.items():
        if len(platforms) >= 2:
            indicators.append(
                f"Same profile image used on: {', '.join(platforms)}"
            )

    return indicators
