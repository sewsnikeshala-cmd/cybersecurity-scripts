import hashlib
import time


target_hash = input("Enter target MD5 hash: ").strip()

wordlist_path = input("Enter path to wordlist: ").strip()

start_time = time.time()

attempts = 0

print("\n[*] Starting dictionary attack...")

try:

    with open(wordlist_path, "r") as f:
        for line in f:

            word = line.strip()

            attempts += 1
            print(f"[*] Attempt {attempts}: {word}")


            hashed_word = hashlib.md5(word.encode()).hexdigest()


            if hashed_word == target_hash:

                end_time = time.time()
                total_time = round(end_time - start_time, 4)

                print(f"\n[+] Password FOUND: {word}")
                print(f"[+] Cracked in {attempts} attempts ({total_time} seconds)")
                break
        else:

            print(f"\n[-] Password not found after {attempts} attempts.")

except FileNotFoundError:
    print("[!] Wordlist file not found. Check the path and try again.")


end_time = time.time()
print(f"[*] Time taken: {round(end_time - start_time, 4)} seconds")
