def show(username, results, indicators, score):
    print("\nOSINT REPORT")
    print("============")
    print(f"Target username: {username}\n")

    for r in results:
        print(f"[{r.get('platform')}]")
        for k, v in r.items():
            if k == "platform":
                continue
            print(f"- {k.replace('_',' ').title()}: {v}")
        print()

    print("Correlation Indicators:")
    if indicators:
        for i in indicators:
            print(f"- {i}")
    else:
        print("- None")

    print(f"\nCorrelation confidence (possible same individual): {score}%")

    # Warning for weak correlation
    if score < 40:
        print("\n⚠️ WARNING:")
        print(
            "Multiple accounts may share the same username but appear to belong "
            "to different individuals. Do NOT assume identity."
        )

    # Manual verification checklist
    print("\nManual Verification Checklist:")
    print("[ ] Compare profile images manually")
    print("[ ] Verify cross-linked profiles")
    print("[ ] Check writing style and language")
    print("[ ] Review posting topics and activity time")
    print("[ ] Inspect external links manually")

    print("\nDisclaimer:")
    print("All information shown is publicly available.")
    print("No private data was accessed.")
