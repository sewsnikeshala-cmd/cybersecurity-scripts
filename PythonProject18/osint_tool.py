import webbrowser

def osint_search(username):
    sites = [
        f"https://github.com/{username}",
        f"https://twitter.com/{username}",
        f"https://www.instagram.com/{username}",
        f"https://www.facebook.com/{username}"
    ]

    for site in sites:
        print("Opening:", site)
        webbrowser.open(site)

if __name__ == "__main__":
    username = input("Enter username to search: ")
    osint_search(username)