import random
import string

# set your characters
chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)

# define a substitution key
keys = chars.copy()

random.shuffle(keys)

# ENCRYPTION
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

# iterate through each letters
for letter in plain_text:
    index = chars.index(letter)
    cipher_text += keys[index]

print(f"original message: {plain_text}")
print(f"Encrpted Message: {cipher_text}")

# Decrypt
cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = keys.index(letter)
    plain_text += chars[index]

print(f"The decryted message is {cipher_text}")
print(f"the original message is {plain_text}")
