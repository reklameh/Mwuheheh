
import random

player = {
    "name": "", 
    "hp": 250, 
    "gold": 100,
}

inventory = [
    "healing Potion"
]

shop = {
    "Bow": 50,
    "Iron Armor": 120
}

player["name"] = input("Enter your name: ")

running = True
while running:
    print("Choose action:")
    print("1. Fight monster.")
    print("2. Open inventory")
    print("3. Check stats")
    print("4. Open Shop")
    print("5. Quit game")

    player_choice = int(input("Choose one! "))

    if player_choice == 1:
        goblin_dmg = random.randint(50, 100)
        print("A wild Goblin appeared!")
        player["hp"] = player["hp"] - goblin_dmg

        if player["hp"] > 0:
            gold_received = random.randint(20, 50)
            player["gold"] += gold_received
            print("You won!")
            print(f"Your HP remaining: {player['hp']}")
            print(f"You've earned {gold_received} Gold")       
            print(f"Total gold: {player['gold']}")
            
        else:
            print("You lose... You will respawned at tavern")
            running = False

    elif player_choice == 2:
        print("=== INVENTORY ===")
        print(inventory)
            
    elif player_choice == 3:
        print(f"=== Player Stats ===")
        print(f"Name: {player['name'].capitalize()}")
        print(f"HP: {player['hp']}")
        print(f"Gold: {player['gold']}")

    elif player_choice == 4:
        print("Welcome to shop!")
        print(f"1. Bow: {shop['Bow']}G ")
        print(f"2. Iron Armor: {shop['Iron Armor']}G ")
        buying = int(input("What're ya buyin'? "))
       
        if buying == 1:
             player["gold"] -= shop["Bow"]
             if player["gold"] >= shop["Bow"]:
                 print(inventory.append("Bow"))
                 print("You've bought a Bow")
             else:
                   print("You didn't have enough Gold")
               

        elif buying == 2:
            player["gold"] -= shop["Iron Armor"]
            if player["gold"] >= shop["Iron Armor"]:
                print(inventory.append("Iron Armor"))
                print("You've bought an Iron armor")
            else:
                print("You didn't have enough gold")

    elif player_choice == 5:
        print("INVENTORY")
        print(inventory)


    elif player_choice== 6:
        print("Goodbye!")
        running = False

    else:
        print("Invalid")

    print()