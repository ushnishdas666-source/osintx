def calculate(indicators):
    score = 20

    for i in indicators:
        text = i.lower()

        if "same profile image" in text:
            score += 40
        elif "cross-link detected" in text:
            score += 30
        elif "same username" in text:
            score += 10
        elif "multiple public profiles" in text:
            score += 5

    return min(score, 95)
