import random

# Kelas Hero 
# -berisi data hero dan method hero
class Hero:
  def __init__(self, name, hp, hp_max, attack_power):
    self.name = name
    self.hp = hp
    self.hp_max = hp_max
    self.attack_power = attack_power

  def attack(self, target, damage):
    target.hp -= damage
    print(f"\n-{self.name} menyerang {target.name} dengan damage {damage:.1f}")
    print(f"{target.name} memiliki sisa hp {target.hp:.1f}")
    return damage

  def is_alive(self):
    if self.hp > 0:
      return True
    else:
      return False

  def showstat(self):
    print("=" * 22)
    print(f"Hero Class: {self.__class__.__name__}")
    print(f"Hero Name: {self.name}")
    print(f"Hero HP: {self.hp}")
    print(f"Hero Max HP: {self.hp_max}") 
    print(f"Hero Attack Power: {self.attack_power}")
    print("=" * 22)


# Kelas Role Hero
# Berisi method skill masing masing role
class Warrior(Hero):

  def Skill(self, target):
    skill_damage = self.attack_power + 10
    self.attack(target, skill_damage)
    print("musuh terkena stunt")

class Mage(Hero):
  
  def Skill(self, target):
    skill_damage = self.attack_power * 1.5
    self.attack(target, skill_damage)
    print("Damage meningkat")

class Archer(Hero):
  
  def Skill(self, target):
    angka = random.random()
    if angka < 0.5:
      skill_damage = self.attack_power * 2
      self.attack(target, skill_damage)
      print("Crit")
