import random


player= {
        "Name": "",
        "Hp": 100,
        "Gold": 0,
        "Damage": None
}

inventory= [
            "Potion of Healing",
]

goblin= {
        "Hp": 120,
        "Damage": None
}


player["Name"]= input("What's your name? ")
print(f"Welcome {player['Name'].capitalize()}!")

#Option2
running= True
while running:
     
    print("You've spawned into a new world. What will you do?")
    print("1. Fight monster")
    print("2. Open inventory")
    print("3. Check stats")
    print("4. Quit")

    player_choose= int(input("  "))


    if player_choose == 1:
          #Battle log
        def attack(hp, dmg): 
            return hp - dmg
        goblin["Damage"] =  random.randint(20, 31)
        player["Damage"] =  random.randint(10, 21)
        print("A wild Goblin appeared!!")
        goblin["Hp"]= attack(goblin["Hp"], player["Damage"])
        player["Hp"]= attack(player["Hp"], goblin["Damage"])
        print(f"You've attacked the Goblin, dealt {player['Damage']} to it")
        print(f"The Goblin has {goblin['Hp']} HP remained")
        print(f"The Goblin has attacked you back, dealt {goblin['Damage']} to you")

        if goblin["Hp"] <= 0:
            print("The goblin has defeated")
            print("You've won!")
            player['Gold']+= random.randint(10, 20)
            print(f"You've earned: {player['Gold']}G")
                        
                                                
        if player["Hp"] > 0:
            print(f"You has {player['Hp']} HP remained")
        else:
                print("You lose... You will respawned at the tavern")
                running= False


                   
    elif player_choose == 2:
        print(f"=== Inventory ===")
        for nomor, items in enumerate(inventory, start= 1):
             print(f"{nomor}. {items}")
        use_item= int(input("Pick an item or press 0 to exit 2"))

        if use_item== 1:

            print("You using a potion")
            inventory.remove("Potion of Healing")
            def heal(hp, amount):
                return hp + amount
            player["Hp"]= heal(player["Hp"], 30)
            print(f"You've been healed. Your Hp: {player['Hp']}")
        else:
             print("You close your inventory")
            

    elif player_choose == 3:
           for key, value in player.items():
                print(f"{key.capitalize()}: {value}")
        
    elif player_choose == 4:
           print(f"Goodbye, {player['Name'].capitalize()}")
           running= False

    else:
         print("Option invalid")

    print()