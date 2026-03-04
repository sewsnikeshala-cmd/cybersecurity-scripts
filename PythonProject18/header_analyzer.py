import requests

url = input("Enter target URL: ").strip()

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy"
]

print(f"\n[*] Sending request to {url}...\n")

try:

    response = requests.get(url, timeout=10)

    headers = response.headers

    score = 0

    for header in SECURITY_HEADERS:

        if header in headers:

            print(f"[PRESENT] {header} : {headers[header]}")

            score += 1
        else:

            print(f"[MISSING] {header}")

    print(f"\nSecurity Score: {score} / {len(SECURITY_HEADERS)}")

    if score < len(SECURITY_HEADERS):
        missing = len(SECURITY_HEADERS) - score
        print(f"[!] This server is MISSING {missing} important security headers.")
        print("Consider reporting these findings in a penetration test report.")
    else:
        print("[+] All recommended security headers are present.")


except requests.ConnectionError:
    print("[!] Could not connect to the target URL.")


except requests.Timeout:
    print("[!] Request timed out.")
