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
    def __init__(self, name, happy):
        self.name = name
        self.happy = happy

    def play(self, time):
        self.happy += time
    