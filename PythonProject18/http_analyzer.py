import requests

def analyze_http(url):
    try:
        response = requests.get(url)

        print("\n=== HTTP Security Analysis ===")
        print("Status Code:", response.status_code)

        headers = response.headers

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "Strict-Transport-Security"
        ]

        for header in security_headers:
            if header in headers:
                print(f"[+] {header}: Present")
            else:
                print(f"[-] {header}: Missing")

    except requests.exceptions.RequestException:
        print("Connection error")

if __name__ == "__main__":
    url = input("Enter website URL: ")
    analyze_http(url)