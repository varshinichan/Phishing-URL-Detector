def detect_phishing(url):

    score = 0

    # Rule 1: URL length
    if len(url) > 50:
        score += 1

    # Rule 2: Presence of @
    if "@" in url:
        score += 1

    # Rule 3: Presence of -
    if "-" in url:
        score += 1

    # Rule 4: Too many dots
    if url.count(".") > 3:
        score += 1

    # Rule 5: HTTP instead of HTTPS
    if url.startswith("http://"):
        score += 1

    if score >= 2:
        return "SUSPICIOUS URL"
    else:
        return "SAFE URL"


while True:

    print("\n===== PHISHING URL DETECTOR =====")

    url = input("Enter URL (or type exit): ")

    if url.lower() == "exit":
        break

    result = detect_phishing(url)

    print("\nResult:", result)