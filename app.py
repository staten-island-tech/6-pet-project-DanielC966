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
    def __init__(self, name, happy, hungry, energy, inventory):
        self.name = name
        self.__happy = happy
        self.hungry = hungry
        self.energy = energy
        self.inventory = inventory
    
    def checkStats(self):
        print(f"{self.name}'s Stats:")
        print(f"    Happiness: {self.__happy}/10")
        print(f"    Hunger: {self.hungry}/10")
        print(f"    Energy: {self.energy}/10")
        print(f"    Inventory: {self.inventory}")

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
        if self.inventory["atk"] > opponent.inventory["atk"]:
            print("idk")
weapons = [
    {
        "item": "twig",
        "atk": 5
    },
    {
        "item": "g17 gen 6",
        "atk": 100
    }
]
    
# All stats have a max of 10
# Every play() is [-1 energy] & [happiness + time played]
# Every feed() is [hunger + amount fed] & [energy + (1/2)amount fed]
# Name, Happiness, Hunger, Energy

kingly = Pet("kingly", 9, 2, 0, ["twig"])
kingvon = Pet("von", 1, 2, 10, ["g17 gen 6"])
kingly.checkStats()
kingly.play(3)
kingly.checkStats()
kingly.feed(30)
kingly.checkStats()
kingly.play(11)
kingly.checkStats()
kingly.fight(kingvon)