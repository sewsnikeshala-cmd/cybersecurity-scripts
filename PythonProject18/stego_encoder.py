"""
stego_encoder.py
Part 3 – Simple LSB Steganography Encoder

This script hides a secret message inside an image
using the Least Significant Bit (LSB) technique.

Ethical Notice:
Steganography techniques should only be used for
educational or authorised security research purposes.
"""

from PIL import Image  # Pillow library for image processing

# -----------------------------
# Collect User Input
# -----------------------------
image_path = input("Enter image filename (example: image.png): ").strip()
secret_message = input("Enter secret message to hide: ").strip()

# Add a delimiter to mark end of message during decoding
# This helps a forensic analyst know where hidden data stops.
secret_message += "###END###"

# Convert message to binary format
# Each character is converted into 8-bit binary
binary_message = ''.join(format(ord(char), '08b') for char in secret_message)

# -----------------------------
# Open Image
# -----------------------------
try:
    img = Image.open(image_path)
except Exception as e:
    print(f"[!] Error opening image: {e}")
    exit()

# Convert image to RGB (ensures consistent pixel format)
img = img.convert("RGB")

pixels = list(img.getdata())

new_pixels = []
binary_index = 0
binary_length = len(binary_message)

# -----------------------------
# Hide Data Using LSB
# -----------------------------
# We modify the least significant bit of each RGB value.
# This causes minimal visible distortion.
for pixel in pixels:
    r, g, b = pixel

    if binary_index < binary_length:
        # Modify red channel LSB
        r = (r & ~1) | int(binary_message[binary_index])
        binary_index += 1

    if binary_index < binary_length:
        # Modify green channel LSB
        g = (g & ~1) | int(binary_message[binary_index])
        binary_index += 1

    if binary_index < binary_length:
        # Modify blue channel LSB
        b = (b & ~1) | int(binary_message[binary_index])
        binary_index += 1

    new_pixels.append((r, g, b))

# Check if message fits inside image
if binary_index < binary_length:
    print("[!] Message too large for this image.")
    exit()

# -----------------------------
# Save New Image
# -----------------------------
encoded_img = Image.new(img.mode, img.size)
encoded_img.putdata(new_pixels)
encoded_img.save("encoded_image.png")

print("\n[+] Secret message successfully hidden!")
print("[+] Saved as encoded_image.png")

# -----------------------------
# What Happens in Real Security Work?
# -----------------------------
"""
In a real security investigation:

1. Analysts inspect suspicious images.
2. Tools like Steghide or zsteg are used to detect hidden data.
3. If hidden data is found, it may reveal:
   - Malware commands
   - Exfiltrated credentials
   - Hidden payloads

In penetration testing, steganography may be used
to demonstrate data exfiltration risks.
"""