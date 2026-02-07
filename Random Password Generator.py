import random as rd

def Random_Password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()"

    password = ""

    for i in range(length):
        character = rd.choice(characters)

        password += character
    
    return password

desired_length = int(input("Enter the length of the password:- "))
print(Random_Password(desired_length))