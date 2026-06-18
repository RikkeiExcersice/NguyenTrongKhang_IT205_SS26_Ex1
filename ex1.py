class Character:
    """
    Base class representing a game character.
    """

    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    """
    Warrior class inherited from Character.
    """

    def __init__(self, name, hp, attack_power, bonus_armor):
        # Call constructor of parent class
        super().__init__(name, hp, attack_power)

        # Warrior-specific attribute
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        """
        Calculate total combat power.
        """
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        """
        Overload the '>' operator.
        Compare warriors based on total combat power.
        """
        return self.get_total_power() > other.get_total_power()


# ==========================
# Test Program
# ==========================

w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")