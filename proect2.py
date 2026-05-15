import random
import string 
print("Генератор Паролей")
lenght = int(input("Какой длины нужен пароль? "))
characters = string.ascii_letters + string.digits + string.punctuation

password = " "
for i in range(lenght):
    password += random.choice(characters)

print("ТВой пароль:", password)
