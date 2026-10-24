

print(f"A wild Caterpie appeared!!")
print(f"Choose your action")
print(f"1. Skills")
print(f"2. Items")
print(f"3. Run")

player_choice = input("1, 2, 3? ")

def duel(pokemon, enemy, skill1, skill2, dmg1, dmg2, hp, e_hp, item1, item2):

    if   player_choice == "1": 
            skill = input("Choose you skill: ")
            print("1. scratch")
            print("2, ember")
            if  skill == "1":
                print(f"{pokemon} used {skill1} to {enemy}")
                print(f"it has dealt {dmg1} damage to {enemy}!")
            elif skill == "2":
                print(f"{pokemon} has used {skill2} to {enemy}")
                print(f"it has dealt {dmg2} to {enemy}")
    

duel("Charmander", "Caterpie", "scratch", "ember", 35, 60, 100, 100, "pokeball", "Canari bread")