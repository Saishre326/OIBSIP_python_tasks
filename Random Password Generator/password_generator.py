import random
import string

print("=== Simple Password Generator ===")

length = int(input("Enter password length: "))

# character sets
chars = string.ascii_letters + string.digits + string.punctuation

password = "".join(random.choice(chars) for _ in range(length))

print("\nGenerated Password:", password)
