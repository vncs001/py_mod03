#!python3
import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")

    players: list[str] = [
                "Thorin", "balin", "dwalin",
                "Fili", "Kili", "Oin", "víli", "thrainor",
                "Gloin", "Dori",  "Kazad",
                "Bifur", "bofur", "bombur", "dain", "rurik",
        ]
    print(f"Initial list of players: {players}\n")

    all_cap = [name.capitalize() for name in players]
    only_cap = [name for name in players if name == name.capitalize()]
    print(f"New list with all names capitalized: {all_cap}")
    print(f"New list of capitalized names only: {only_cap}\n")

    scores = {name: random.randint(0, 1000) for name in all_cap}
    print(f"Score dict: {scores}")

    average = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {average}")

    high_scores = {name: s for name, s in scores.items() if s > average}
    print(f"High scores: {high_scores}")
