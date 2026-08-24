import random 

target =  random.randint(1,100)

while True:
    user_choice = input("Guss the target  or Quit(Q):")

    if (user_choice == "Q"):
        break
    user_choice = int(user_choice)
    if (user_choice == target):
        print("Successfully You guess correct target ::")
        break
    elif (user_choice < target):
        print("Your Number was to small . Take a bigger guess ..")
    else:
        print("Your Number was too big. Take a smaller guess ..  ")
print("----- Game Over ----")