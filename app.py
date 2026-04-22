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
    def __init__(self, name, happy, hungry, energy):
        self.name = name
        self.__happy = happy
        self.hungry = hungry
        self.energy = energy
    
    def checkStats(self):
        print(f"{self.name}'s Stats:")
        print(f"    Happiness: {self.__happy}/10")
        print(f"    Hunger: {self.hungry}/10")
        print(f"    Energy: {self.energy}/10")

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
        hungry += amount
        energy += amount/2

kingly = Pet("kingly", 9, 2, 0)
kingly.play(3)
kingly.checkStats()
kingly.feed(30)
kingly.checkStats()