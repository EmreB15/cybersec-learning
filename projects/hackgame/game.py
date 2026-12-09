import random
import json
import os

MAX_HP = 30
XP_PER_FIGHT = 5
GOLD_TO_REST = 10
SAVE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save.json")


def new_player(name: str) -> dict:
    return {"name": name, "hp": MAX_HP, "gold":0, "xp":0}


def show_status(player: dict) -> None:
    print(f"{player['name']} | HP {player['hp']}/{MAX_HP} | Gold {player['gold']} | XP {player['xp']}")

def explore(player: dict) -> None:
    if random.randint(1,2) == 1:
        gold_found = random.randint(1,20)
        player["gold"] += gold_found
        print(f"You found {gold_found} gold.")
    else:
        damage_taken = random.randint(1,10)
        player["hp"] -= damage_taken
        player["xp"] += XP_PER_FIGHT
        print(f"A goblin hits you for {damage_taken}. +{XP_PER_FIGHT} XP")

def rest(player: dict) -> None:
    if player["gold"] < GOLD_TO_REST:
        print(f"Not enough gold to rest (need {GOLD_TO_REST})")
    else:
        player["gold"] -= GOLD_TO_REST
        player["hp"] = MAX_HP
        print("You rest. HP restored")

def save_game(player: dict, path:str) -> None:
    with open(path, mode="w") as f:
        json.dump(player, f)

def load_game(path:str) -> dict:
    with open(path, mode="r") as f:
        return json.load(f)

def is_valid_save(data: object) -> bool:
    if not isinstance(data, dict):
        return False
    elif set(data) != {"name", "hp", "gold", "xp"}:
        return False
    elif not isinstance(data["name"], str) or not isinstance(data["hp"], int) or not isinstance(data["gold"], int) or not isinstance(data["xp"], int):
        return False
    elif data["hp"] <= 0 or data["hp"] > MAX_HP or data["gold"] < 0 or data["xp"] < 0:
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
        else:
            print("Unknown command")


if __name__ == "__main__":
    main()
