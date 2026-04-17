import random
from models import *
from engine import battle
from data import hero_list


# Tampilkan daftar hero & pilih hero
def lobby():
  print("\n=== Daftar Hero ===")
  for i, (name, hero) in enumerate(hero_list.items(), 1):
    print(f"  {i}. {name} ({hero.__class__.__name__}) - HP: {hero.hp} | ATK: {hero.attack_power}")
  
  heroes = list(hero_list.values())
  
  while True:
    try:
      pilihan = int(input("\nChoose your hero (number): "))
      if 1 <= pilihan <= len(heroes):
        hero_choice = heroes[pilihan - 1]
        print(f"\nKamu memilih: {hero_choice.name}")
        return hero_choice
      else:
        print("Nomor tidak valid!")
    except ValueError:
      print("Choose the right hero")


# Menu utama
def mainmenu():
  while True:
    print("\n" + "=" * 30)
    print("Hi fighter, Welcome to the game")
    print("Are you ready for the battle?")
    print("1. Start")
    print("2. Exit")
    print("=" * 30)
    pilihan = input("1 or 2: ")
    if pilihan == "1":
      # Pilih hero player
      print("\n--- Pilih Hero KAMU ---")
      hero_player = lobby()
      
      # Pilih hero musuh
      print("\n--- Pilih Hero MUSUH ---")
      hero_enemy = lobby()
      
      # Mulai battle!
      print("\n" + "=" * 30)
      print(f"  {hero_player.name} VS {hero_enemy.name}")
      print("=" * 30)
      battle(hero_player, hero_enemy)
      
    elif pilihan == "2":
      print("Goodbye fighter!")
      exit()


if __name__ == "__main__":
  mainmenu()