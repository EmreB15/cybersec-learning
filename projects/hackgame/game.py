import random
import json
import os

MAX_HP = 30
GOLD_TO_REST = 10
SAVE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save.json")
SHOP = {"potion":15, "sword":50}
POTION_HEAL = 15
SWORD_BLOCK = 3
ORC_MAX_DAMAGE = 15
GOBLIN_MAX_DAMAGE = 10
ORC_XP = 10
GOBLIN_XP = 5

AVAILABLE_WEAPONS = ["fists", "sword"]

def new_player(name: str) -> dict:
    return {"name": name, "hp": MAX_HP, "gold":0, "xp":0, "potions":0, "weapon": "fists",}


def show_status(player: dict) -> None:
    print(f"{player['name']} | HP {player['hp']}/{MAX_HP} | Gold {player['gold']} | XP {player['xp']} | Potions {player['potions']} | Weapon {player['weapon']}")

def explore(player: dict) -> None:
    if random.randint(1,2) == 1:
        gold_found = random.randint(1,20)
        player["gold"] += gold_found
        print(f"You found {gold_found} gold.")
    else:
        monster = random.randint(1,3)
        if monster == 1:
            monster = "An orc"
            damage_taken = random.randint(1, ORC_MAX_DAMAGE)
            xp_gained = ORC_XP
        else:
            monster = "A goblin"
            damage_taken = random.randint(1, GOBLIN_MAX_DAMAGE)
            xp_gained = GOBLIN_XP
        if player["weapon"] == "sword":
            damage_taken = 0 if damage_taken <= SWORD_BLOCK else damage_taken - SWORD_BLOCK
        player["hp"] -= damage_taken
        player["xp"] += xp_gained
        print(f"{monster} appeared, hitting you for {damage_taken}")


def rest(player: dict) -> None:
    if player["gold"] < GOLD_TO_REST:
        print(f"Not enough gold to rest (need {GOLD_TO_REST})")
    else:
        player["gold"] -= GOLD_TO_REST
        player["hp"] = MAX_HP
        print("You rest. HP restored")

def shop(player: dict)-> None:
    while True:
        print(f"potion - {SHOP['potion']} gold | sword - {SHOP['sword']} gold")
        choice = input("> ")
        if choice == "sword":
            if player["weapon"] == "sword":
                print("Already own sword, buy something else or leave shop")
            elif player["gold"] < SHOP["sword"]:
                print("Too poor, explore more and come back!")
            else:
                player["weapon"] = "sword"
                player["gold"] -= SHOP["sword"]
                print(f"Sword purchased. Remaining gold: {player['gold']}")
        elif choice == "potion":
            if player["gold"] < SHOP["potion"]:
                print("Too poor, explore more and come back!")
            else:
                player["potions"] += 1
                player["gold"] -= SHOP["potion"]
                print(f"Potion purchased. Remaining gold: {player['gold']}")
        elif choice == "leave":
            print("Left Shop...")
            break
        else:
            print("Unknown choice")

def drink_potion(player: dict) -> None:
    if player["potions"] == 0:
        print("No potions to drink")
    else:
        if player["hp"] == MAX_HP:
            print("Already max health.")
        else:
            player["potions"] -= 1
            healing = POTION_HEAL if player["hp"] + POTION_HEAL <= MAX_HP else MAX_HP - player["hp"]
            player["hp"] += healing
            print(f"Drank potion and healed by {healing}")

def save_game(player: dict, path:str) -> None:
    with open(path, mode="w") as f:
        json.dump(player, f)

def load_game(path:str) -> dict:
    with open(path, mode="r") as f:
        return json.load(f)

def is_valid_save(data: object) -> bool:
    if not isinstance(data, dict):
        return False
    elif set(data) != {"name", "hp", "gold", "xp", "potions", "weapon"}:
        return False
    elif not isinstance(data["name"], str) or not isinstance(data["hp"], int) or not isinstance(data["gold"], int) or not isinstance(data["xp"], int) or not isinstance(data["potions"], int) or not isinstance(data["weapon"], str):
        return False
    elif data["hp"] <= 0 or data["hp"] > MAX_HP or data["gold"] < 0 or data["xp"] < 0 or data["potions"] < 0 or data["weapon"] not in AVAILABLE_WEAPONS:
        return False
    else:
        return True



def main() -> None:
    try:
        player = load_game(SAVE_PATH)
        if not is_valid_save(player):
            print("Save file is corrupt or has been tampered with. Starting a new game")
            player = new_player(input("Enter a player name: "))
        else:
            print("Welcome back")
    except FileNotFoundError:
            player = new_player(input("Enter a player name: "))
    except json.JSONDecodeError:
            print("Save file is corrupt or has been tampered with. Starting a new game")
            player = new_player(input("Enter a player name: "))
    while True:
        show_status(player)
        command = input("> ")
        if command == "e":
            explore(player)
            if player["hp"] <= 0:
                print("You died.")
                break
        elif command == "r":
            rest(player)
        elif command == "q":
            save_game(player ,SAVE_PATH)
            print("Bye")
            break
        elif command == "s":
            shop(player)
        elif command == "p":
            drink_potion(player)
        else:
            print("Unknown command")


if __name__ == "__main__":
    main()
