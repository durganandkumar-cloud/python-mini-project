import random
import string

characters = string.ascii_letters + string.digits + string.punctuation
pass_length = int(input("Enter your password length: "))

password = ""
for i in range(pass_length):
    password += random.choice(characters)

# Display password
print("\nGenerated Password:")
print(password)


