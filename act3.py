print("enter 1 for car and 2 for bike")
choice = int(input("enter your choice: "))
if choice == 1:
    print("enter 1 for sudan and 2 for suv")
    car_modle = int(input("enter you choice2: "))
    if car_modle == 1:
        print("you have selected sudan")
    else:
        print("you have slected suv")
elif choice == 2:
    print("select 1 for Yamaha and 2 for scooter")
    bike_modle = int(input("enter your choice: "))
    if bike_modle == 1:
        print("you have selected yahmha")
    else:
        print("you have selected scooter")
else:
    print("you have selected a wrong choice")