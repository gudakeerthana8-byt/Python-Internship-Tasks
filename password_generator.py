
import secrets
import string
characters = string.ascii_letters + string.digits + string.punctuation
while True:
    length = int(input("Enter password length (minimum 8): "))
    if length < 8:
        print("Password must be at least 8 characters.")
        continue
    count = int(input("How many passwords do you want? "))
    for i in range(count):
        password = ""
        for j in range(length):
            password += secrets.choice(characters)
        print("Password", i + 1, ":", password)
    choice = input("Generate again? (yes/no): ")
    if choice.lower() != "yes":
        print("Thank you!")
        break
