def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char

    return result

if __name__ == "__main__":
    choice = input("Encrypt or Decrypt (e/d): ")
    text = input("Enter text: ")
    shift = int(input("Enter shift value: "))

    if choice.lower() == "e":
        print("Encrypted:", caesar_cipher(text, shift))
    else:
        print("Decrypted:", caesar_cipher(text, -shift))