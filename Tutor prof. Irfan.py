import random
import math

def atk_result(a, b):
    return a - b

class Player:
    def __init__(self, health=100, energy=100, ):
        self.hp = health
        self.energy = energy
        self.level = 1
        self.exp = 0
        self.exp_to_next_level = 100

    def exp_gained(self, amount):
        self.exp += amount

    def attack(self, dmg):
        self.dmg = dmg
        self.energy -= 10

class Monster1:
    def __init__(self, name="Goblin", health=25, level = 1):
        self.hp = health
        self.name = name
        self.level = level

    def attack(self, dmg):
        self.dmg = dmg

    def restore_hp(self, amount):
        goblin.hp += amount

player = Player()
goblin = Monster1()
goblin.restore_hp(goblin.hp)

running = True
while running:
    print("1. Explore.\n 2. Check stats.\n 3. Exit.")

    option_1 = int(input(f"Choose! "))

    print()

    if option_1 == 1:
        print(f"A wild Goblin appeared!")
        print("What would you do?\n 1. Attack.\n 2. Check mob stats.\n 3. Avoid.")
        option_2 = int(input(""))

        print()
        
        if option_2 == 1:

            battle = True

            while battle:
                print("1. Slash.\n 2. Flee.")
                battle_opt = int(input(""))

                print()

                if battle_opt == 1:
                    if player.energy <= 0:
                        print("You've run out of energy...")

                    elif player.energy >= 0:
                        player.attack(random.randint(1, 5))
                        goblin.attack(random.randint(5, 6))

                        print(f"You use slash.\n You dealt {player.dmg} damage!")
                        
                        goblin.hp = atk_result(goblin.hp, player.dmg)
                        player.hp = atk_result(player.hp, goblin.dmg)
                        
                        print(f"Goblin has {goblin.hp} remained")
                        print(f"The {goblin.name} growl at you and dealt {goblin.dmg}!\n You have {player.hp}")

                        player.energy += 5

                        if goblin.hp <= 0:
                            player.exp_gained(50)
                            print(f"You've won! {player.exp}EXP gained.")
                            goblin.restore_hp()

                            battle = False

                            print()

                        elif player.hp <= 0:
                            print("You've died...\n You will spawn at tavern.")
                            goblin.restore_hp()

                            battle = False                                                
                    else:
                        print("Input the valid option.")
                    
                else:
                    print("You've fleed")
                    battle = False

        if player.exp >= player.exp_to_next_level:
            player.level += 1
            player.exp -= player.exp_to_next_level
            print("Level up!")

            if

        elif option_2 == 2:
            print(f"{goblin.name} STATS:\n {goblin.__dict__}")
                
        else:
            print()            
            

    elif option_1 == 2:
        print(player.__dict__)

    elif option_1== 3:
        print("Bye.")
        running=False

    else:
        print("INPUT YANG BENER GOBLOG!!")

