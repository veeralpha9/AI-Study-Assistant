import random 
import string

charValues =  string.ascii_letters + string.digits + string.punctuation

n= int(input("Choose you Password lenght :"))
password =""
for i in range (n):
    password += str(random.choice(charValues))

print("Your password is :- ",password)