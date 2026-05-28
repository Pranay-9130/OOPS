class Gamecharacter:
    def __init__(self, health, energy):
        self.__health = health
        self.__energy = energy
    def attack(self):
        if self.__energy < 10:
            print("not enough energy to attack")
        else:
            self.__energy -= 10,
            print("attack successful")
    def take_damage(self,amount):
        self.__health -= amount
        if self.__health<=0:
            self.__health=0
    def heal(self,amount):
        self.__health += amount
        if self.__health>100:
            self.__health=100
    def rest(self):
        self.__energy += 20
        if self.__energy>100:
            self.__energy=100
    def get_status(self):
        print(f"health: {self.__health}, energy: {self.__energy}")
hero=Gamecharacter(100,50)
hero.get_status()

hero.get_status()
hero.take_damage(30)
hero.get_status()
hero.heal(20)
hero.get_status()
hero.rest()
hero.get_status()
