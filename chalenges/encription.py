import random
import string

chars = string.ascii_letters + " " + string.punctuation + string.digits
chars = list(chars)
key = chars.copy()
random.shuffle(key)

# Encryption

plain_text = input("Whats your secret message? \n")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Encrypted message {cipher_text}")
print(f"Original message {plain_text}")

# Decryption

cipher_text = input("Whats your secret message? \n")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]


print(f"Encrypted message {cipher_text}")
print(f"Original message {plain_text}")
