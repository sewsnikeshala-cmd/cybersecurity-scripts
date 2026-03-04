first = input("Enter first name : ").strip().lower()
last = input("Enter last name : ").strip().lower()
domain = input("Enter domain (leave blank to skip): ").strip().lower()

permutations = []

print("\n[*] Generating permutations...\n")
permutations.append(first)  # firstname
permutations.append(last)  # lastname
permutations.append(first + last)
permutations.append(f"{first}.{last}")
permutations.append(f"{first}_{last}")
permutations.append(last + first)
permutations.append(f"{last}.{first}")
permutations.append(f"{first[0]}.{last}")
permutations.append(first[0] + last)
permutations.append(first + last[0])
permutations.append(f"{first}.{last[0]}")


for i in range(1, 100):
    permutations.append(f"{first}{i}")


for year in range(1990, 2006):
    permutations.append(f"{first}{year}")

permutations.append(first.upper())

permutations.append(f"{first.capitalize()}.{last.capitalize()}")


emails = []
if domain:
    for user in permutations:
        emails.append(f"{user}@{domain}")


if domain:
    permutations.extend(emails)


permutations = list(dict.fromkeys(permutations))


output_path = "permutations.txt"
with open(output_path, "w") as f:
    for entry in permutations:
        f.write(entry + "\n")


print(f"[+] {len(permutations)} permutations generated.")
print(f"[+] Saved to {output_path}\n")


print("Preview (first 10):")
for entry in permutations[:10]:
    print(entry)




