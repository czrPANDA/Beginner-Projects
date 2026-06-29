

age = input("How old are you?: ")

age = float(age)
age = int(age)

if age < 15:
    print("You are too young to do any sort of driving!")

elif age == 15:
    permit = input("Do you have a permit?: ")
    if permit == "yes" or permit == "Yes":
         print("You are allowed to drive only if you have a passenger at all times that is 21+ with a valid driver's license!")
    elif permit == "no" or permit == "No":
         print("You cannot drive as you are not old enough for a provisional license!")

elif 16 <= age < 18:
    permit = input("Do you have a permit?: ")
    if permit == "yes" or permit == "Yes":
        print("You are allowed to drive only if you have a passenger at all times that is 21+ with a valid driver's license!")
    elif permit == "no" or permit == "No":
        license = input("Do you happen to have a provisional license?: ")
        if license == "Yes" or license == "yes":
            print("You can drive by yourself, but you have a set of rules you must abide by since you only have a provisional license!")
        elif license == "No" or license == "no":
            print("You are not certified to do any form of driving!")

elif age >= 18:
    permit = input("Do you have a permit?: ")
    if permit == "yes" or permit == "Yes":
         print("Since you are 18+, your permit is no longer valid! Please apply for a license as soon as possible!")
    elif permit == "no" or permit == "No":
         license = input("Do you happen to have a license?: ")
         if license == "Yes" or license == "yes":
             print("You can drive by yourself! Be safe!")
         elif license == "No" or license == "no":
             print("You are not certified to do any form of driving!")
