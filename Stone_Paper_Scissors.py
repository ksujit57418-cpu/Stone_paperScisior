import random


CHOICES = ["stone", "paper", "scissors"]


def show_main_menu():
    print("\n===== Game Menu =====")
    print("1. Stone - Paper - Scissors")
    print("2. Exit")


def show_game_menu():
    print("\nChoose your move:")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")
    print("4. Back to Main Menu")


def get_player_choice():
    choice_map = {
        "1": "stone",
        "2": "paper",
        "3": "scissors",
    }

    while True:
        show_game_menu()
        choice = input("Enter your choice: ")

        if choice == "4":
            return None

        if choice in choice_map:
            return choice_map[choice]

        print("Invalid choice. Please choose between 1 and 4.")


def get_computer_choice():
    return random.choice(CHOICES)


def find_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "It's a tie!"

    winning_moves = {
        "stone": "scissors",
        "paper": "stone",
        "scissors": "paper",
    }

    if winning_moves[player_choice] == computer_choice:
        return "You win!"

    return "Computer wins!"


def play_stone_paper_scissors():
    print("\nStarting Stone - Paper - Scissors!")

    while True:
        player_choice = get_player_choice()

        if player_choice is None:
            print("Returning to main menu.")
            break

        computer_choice = get_computer_choice()
        result = find_winner(player_choice, computer_choice)

        print("\nRound Result")
        print("------------")
        print(f"You chose: {player_choice.title()}")
        print(f"Computer chose: {computer_choice.title()}")
        print(result)


def main():
    while True:
        show_main_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            play_stone_paper_scissors()
        elif choice == "2":
            print("Thanks for playing!")
            break
        else:
            print("Invalid option. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
