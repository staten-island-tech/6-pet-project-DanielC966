"""

# Activity 1
class Hero:
    def __init__(self, name, money, inventory):
        self.name = name
        self.money = money
        self.inventory = inventory
    def buy(self, item):
        self.inventory.append(item)
kingley = Hero('kingley', 34, ['sword'])
kingley.buy("poton")
#print(kingley.__dict__)

# Activity 2
class Pet:
    def __init__(self, name, happiness):
        self.name = name
        self.__happiness = happiness
    def play(self, amt):
        self.__happiness += amt
    def show_status(self):
        print(f"happiness: {self.__happiness}")

juan = Pet("juan", 30)
juan.play(30)
#juan.show_status()

"""

class Pet:
    def __init__(self, name, health, happy, hungry, energy, inventory):
        self.name = name
        self.health = health
        self.__happy = happy
        self.hungry = hungry
        self.energy = energy
        self.inventory = inventory
    
    def checkStats(self):
        print(f"{self.name}'s Stats:")
        print(f"Health: {self.health}/100")
        print(f"    Happiness: {self.__happy}/10")
        print(f"    Hunger: {self.hungry}/10")
        print(f"    Energy: {self.energy}/10")
        print(f"    Inventory: {self.inventory["name"]}")

    def play(self, time):
        if self.energy >= 1:
            self.energy -= 1

            if self.__happy != 10 and self.__happy+time <= 10:
                self.__happy += time
            elif self.__happy+time > 10:
                self.__happy = 10
        
        elif self.energy == 0 or self.energy < time:
            print(f"*{self.name} has no energy to play.\n")

    def feed(self, amount):
        self.hungry += amount
        self.energy += amount/2
        if self.hungry > 10:
            self.hungry = 10
        if self.energy > 10:
            self.energy = 10
    def fight(self, opponent):
        opponent.health -= self.inventory["atk"]
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} is DEAD.")
        elif opponent.health > 0:
            print(f"Attack successful, {opponent.name} lost {self.inventory["atk"]} health.")

weapons = [
    {
        "id": 1,
        "name": "twig",
        "atk": 5
    },
    {
        "id": 2,
        "name": "glock",
        "atk": 75
    }
]
    
# All stats have a max of 10
# Every play() is [-1 energy] & [happiness + time played]
# Every feed() is [hunger + amount fed] & [energy + (1/2)amount fed]
# Name, Happiness, Hunger, Energy

kingly = Pet("kingly", 100, 9, 2, 0, weapons[0])
kingvon = Pet("von", 90, 1, 2, 10, weapons[1])

kingly.checkStats()
kingvon.checkStats()

kingvon.fight(kingly)

kingly.checkStats()
kingvon.checkStats()

kingvon.fight(kingly)
