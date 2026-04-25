#Origianl code taken from: https://www.dataschool.io/python-probability-simulation/

import random

def simulate_game(num_doors, user_pick, switch):
    doors = list(range(num_doors))
    car = random.choice(doors)
    pick = user_pick
    remaining_doors = set(doors)
    remaining_doors.discard(pick)

    while len(remaining_doors) > 1:
        host_can_open = remaining_doors - {car}
        door_to_remove = random.choice(list(host_can_open))
        remaining_doors.discard(door_to_remove)
    if switch:
        for door in remaining_doors:
            if door != pick:
                pick = door
                break
    return pick == car

def run_simulation(num_doors, user_pick, num_games=1000):
    stay_wins = 0
    switch_wins = 0

    for _ in range(num_games):
        if simulate_game(num_doors, user_pick, switch=False):
            stay_wins += 1
        if simulate_game(num_doors, user_pick, switch=True):
            switch_wins += 1

    stay_rate = stay_wins/num_games
    switch_rate = switch_wins/num_games
    return stay_rate, switch_rate

def main():
    while True:
        try:
            num_doors = int(input("How many doors do you want? "))
            user_pick = int(input(f"Pick a door (0 to {num_doors - 1}): "))

            if user_pick < 0 or user_pick >= num_doors:
                print("Invalid door choice.")
                continue

            stay_rate, switch_rate = run_simulation(num_doors, user_pick)

            print(f"\nStay win percentage: {stay_rate:.2%}")
            print(f"Switch win percentage: {switch_rate:.2%}")

            choice = input("\nDo you want to switch? (yes/no): ").lower()

            if choice == "yes":
                print("\n")
            else:
                print("Good try!\n")

            again = input("Want to you to run it again?! (yes/no): ").lower()
            if again != "yes":
                break

        except ValueError:
            print("Please enter valid numbers.\n")


if __name__ == "__main__":
    main()