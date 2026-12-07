import random

program = ["MAnusia", "Hewan", "Tumbuhan"]



running = True

while running:
    choice = input("Wanna test? (y/n)")
    if choice == "y":
        print(random.choice(program))

    elif choice == "n":
        print("Program ended.")

        running = False

    else:
        print("Enter valid input.")
