
class Character:
    def __init__(self, name, health=100):
        self.name = name
        self.health = health

    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.name} took {amount} damage.")



class ArmoredKnight(Character):
    def __init__(self, name, health=100, armor=0):
        super().__init__(name, health)
        self.armor = armor

    def take_damage(self, amount):
        print(f"Armor blocks {self.armor} damage!")
        reduced_damage = max(0, amount - self.armor)
        super().take_damage(reduced_damage)



arthur = ArmoredKnight("Arthur", 100, 15)

arthur.take_damage(40)

print("Remaining Health:", arthur.health)
