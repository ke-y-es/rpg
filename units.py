# Hero and Enemy unit classes, subclasses, specs and skills
import random

party_inventory = {} # Party inventory storage
party_gold = 0 # Party gold starts at 0

class Hero:
    def __init__(self, hp, max_hp, mp, max_mp, attack_power, magic_power, name):
        """Initializes a Hero unit"""
        self.hp = hp
        self.max_hp = max_hp
        self.mp = mp
        self.max_mp = max_mp
        self.attack_power = attack_power
        self.magic_power = magic_power
        self.name = name
      # Pre-set values
        self.status = [] # No status effects
        self.lvl = 1 # Lvl starts at 1
        self.exp = 0 # Exp starts at 0
        
    def set_name(self, name) -> None:
        """Sets the unit's name"""
        self.name = name
    
    def is_alive(self) -> bool:
        """Checks whether the unit's hp > 0"""
        return self.hp > 0
            
    def take_damage(self, damage: int) -> None:
        """Decreases the unit's health by the damage amount. The unit is defeated if hp reaches 0"""
        self.hp -= damage
        print(f"{self.name} takes {damage} damage.")        
      # Check whether the unit is alive
        if self.is_alive():
            print(f"HP is now {self.hp}.")
        else:
            print(f"{self.name} has been defeated.")

    def attack(self, target) -> None:
        """Attacks a target"""
        damage = round(random.randint(0.95, 1.12, 0.01) * self.attack_power)
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        target.take_damage(damage)

    def restore_hp(self, hp_amount: int) -> None:
        """Restores the unit's hp by the specified amount but never exceeds max hp"""
        if (self.hp + hp_amount) < self.max_hp:
            self.hp += hp_amount
        else:
            self.hp = self.max_hp
        print(f"{self.name} recovers {hp_amount}hp.\nHP is now {self.hp}.")

    def restore_mp(self, mp_amount: int) -> None:
        """Restores the unit's mp by the specified amount but never exceeds max hp"""
        if (self.mp + mp_amount) < self.max_mp:
            self.mp += mp_amount
        else:
            self.mp = self.max_mp
        print(f"{self.name} recovers {mp_amount}mp.\nMP is now {self.hp}.")

    def add_status_to_self(self, buff: str) -> None:
        """Adds a status effect to the unit"""
        if not buff in self.status:
            self.status.append(buff)
            print(f"{self.name} adds '{buff}' to status.")
        else:
            print(f"{self.name} already has '{buff}' applied.")

    def remove_status_from_self(self, buff: str) -> None:
        """Removes a status effect from the unit"""
        if buff in self.status:
            self.status.remove(buff)
            print(f"{self.name} removes '{buff}' from status.")
        else:
            print("No effect.")

    def add_status_to_target(self, target, buff: str) -> None:
        """Adds a status effect to the target"""
        if not buff in target.status:
            target.status.append(buff)
            print(f"{self.name} adds '{buff}' to {target.name}.")
        else:
            print(f"{target.name} already has '{buff}' applied.")

    def remove_status_from_target(self, target, buff: str) -> None:
        """Removes a status effect from the target"""
        if buff in target.status:
            target.status.remove(buff)
            print(f"{self.name} removes '{buff}' from {target.name}.")
        else:
            print("No effect.")

    def use_item(self, item: str) -> None:
        effect = party_inventory[item]["effect"]
        qty = party_inventory[item]["quantity"]
        if qty > 0:
            qty -= 1
            return effect
        else:
            print("You don't have enough of that item")
            return None


class Warrior(Hero):
    def __init__(self, name: str):
        """Initializes a Warrior unit"""
        super().__init__(hp=120, max_hp=120, mp=4, max_mp=4, attack_power=14, magic_power=2, name="Warrior")
    
    def __str__(self):
        """Prints the string below for Warrior units"""
        return f"{self.name} ({self.hp} / {self.max_hp}hp | {self.mp} / {self.max_mp}mp)\nStatus: {self.status}"
  
    def bash(self, target) -> None:
        """Warrior lvl 1 skill: Bashes the target for increased damage"""
        damage = round(random.randint(1.1, 1.3, 0.01) * self.attack_power)
        print(f"{self.name} bashes {target.name} for {damage} damage!")
        target.take_damage(damage)


class Enemy:
    def __init__(self, hp, max_hp, mp, max_mp, attack, magic, name, status=[]):
        """Initializes an Enemy unit"""
        self.hp = hp
        self.max_hp = max_hp
        self.mp = mp
        self.max_mp = max_mp
        self.attack_power = attack
        self.magic_power = magic
        self.name = name
        self.status = status # List empty by default
        
    def is_alive(self) -> bool:
        """Checks whether the unit's hp > 0"""
        return self.hp > 0
        
    def restore_hp(self, hp_amount: int) -> None:
        """Restores the unit's hp by the specified amount but never exceeds max hp"""
        if (self.hp + hp_amount) < self.max_hp:
            self.hp += hp_amount
        else:
            self.hp = self.max_hp
        print(f"{self.name} recovers {hp_amount}hp.\nHP is now {self.hp}.")

    def restore_mp(self, mp_amount: int) -> None:
        """Restores the unit's mp by the specified amount but never exceeds max hp"""
        if (self.mp + mp_amount) < self.max_mp:
            self.mp += mp_amount
        else:
            self.mp = self.max_mp
        print(f"{self.name} recovers {mp_amount}mp.\nMP is now {self.hp}.")

    def add_buff(self, buff: str) -> None:
        """Adds the designated buff to the unit"""
        self.status.append(buff)

    def remove_buff(self, buff: str) -> None:
        """Removes the designated buff from the unit"""
        self.status.remove(buff)

    def take_damage(self, damage: int) -> None:
        """Decreases the unit's health by the damage amount. The unit is defeated if hp reaches 0"""
        self.hp -= damage
        print(f"{self.name} takes {damage} damage.")        
      # Check whether the unit is alive
        if self.is_alive():
            print(f"HP is now {self.hp}.")
        else:
            print(f"{self.name} has been defeated.")

        def attack_random(self, targets: list) -> None:
            """Attacks a random (opposing) target"""
            target = random.choice(targets)
            damage = round(random.randint(0.95, 1.12, 0.01) * self.attack_power)
            print(f"{self.name} attacks {target.name} for {damage} damage!")
            target.take_damage(damage)
        
class Wolf(Enemy):
    def __init__(self):
        """Initializes a Wolf unit"""
        super().__init__(hp=24, max_hp=24, mp=3, max_mp=3, attack_power=4, magic_power=0, name="Wolf", status=[])
      # Pre-set values
        self.lvl = 1
        self.exp = 8
        self.gold = 4

    def __str__(self):
        """Prints the string below for Wolf units"""
        return f"{self.name} ({self.hp} / {self.max_hp}hp | {self.mp} / {self.max_mp}mp)\nStatus: {self.status}"
        
    def bite_random(self, targets: list) -> None:
        """Bites a random (opposing) unit"""
        target = random.choices(targets)
        damage = round(random.randint(1.1, 1.27, 0.01) * self.attack_power)
        print(f"{self.name} bites {target.name} for {damage} damage!")
        target.take_damage(damage)

    def choose_attack(targets: list) -> None:
        """Chooses a random attack to perform on a a random (opposing) target"""
        attacks = ["bite_random", "attack_random"]
        chosen_attack = random.choices(attacks, weights=[3,7], k=1)
        return chosen_attack(targets)
