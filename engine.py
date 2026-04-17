import random
from data import hero_list
from models import *
#Fungsi Main menu



# Fungsi Battle otomatis
def battle(hero_1, hero_2):
  hero1_skill_choice = 5
  hero2_skill_choice = 5

  while hero_1.is_alive() and hero_2.is_alive():
    skill_chance = random.random()

    #User Turn
    if skill_chance < 0.8 and hero1_skill_choice > 0:
      hero_1.Skill(hero_2)
      hero1_skill_choice -= 1
    else:
      hero_1.attack(hero_2, hero_1.attack_power)

    if not hero_2.is_alive():
      print(f"\n{hero_1.name} memenangkan pertarungan")
      exit()


    #Bot Turn
    if skill_chance < 0.8 and hero2_skill_choice > 0:
      hero_2.Skill(hero_1)
      hero2_skill_choice -= 1
    else:
      hero_2.attack(hero_1, hero_2.attack_power)
    

    if not hero_1.is_alive():
      print(f"\n{hero_2.name} memenangkan pertarungan")
      exit()

if __name__ == "__main__":
  mainmenu()