medical_culuse = input("enter Y or N : ")
att = int(input("enter your attendece : "))
if medical_culuse == "Y":
    print("you can go the the exam")
else:
    if att >= 75:
        print("you have to go to exam")
    else:
        print("you are not allowed")