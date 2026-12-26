import random
import json
import os


# 1. Show difficulty menu
def show_menu():
    print("\nChoose Difficulty:")
    print("1. Easy (1 to 50)")
    print("2. Medium (1 to 100)")
    print("3. Hard (1 to 200)")


# 2. Generate secret number
def get_secret_number(max_number):
    return random.randint(1, max_number)


# 3. Get valid guess
def get_valid_guess(max_number):
    while True:
        try:
            guess = int(input("Guess the number: "))

            if guess < 1 or guess > max_number:
                print("Enter a number between 1 and", max_number)
            else:
                return guess

        except ValueError:
            print("Please enter a valid number!")


# 4. Load player data from JSON
def load_player_data():
    if os.path.exists("player.json"):
        try:
            with open("player.json", "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {}

    return {}


# 5. Save player data into JSON
def save_player_data(data):
    with open("player.json", "w") as file:
        json.dump(data, file, indent=4)


# 6. Welcome
print("==============================")
print("     NUMBER GUESSING GAME")
print("==============================")

name = input("Enter your name: ")

print("Welcome,", name)


# Load saved player data
player_data = load_player_data()

# Load separate high scores
high_scores = player_data.get("high_scores", {})
game_played=player_data.get("game_played",0)
game_won=player_data.get("game_won",0)
game_lost=player_data.get("game_lost",0)
play_again = "yes"

while play_again == "yes":

    # 7. Difficulty selection
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        max_number = 50
        difficulty = "Easy"

    elif choice == "2":
        max_number = 100
        difficulty = "Medium"

    elif choice == "3":
        max_number = 200
        difficulty = "Hard"

    else:
        print("Invalid choice! Medium selected.")
        max_number = 100
        difficulty = "Medium"


    # 8. Set maximum attempts
    if difficulty == "Easy":
        max_attempts = 10

    elif difficulty == "Medium":
        max_attempts = 7

    else:
        max_attempts = 5


    # 9. Show high score
    best_score = high_scores.get(difficulty)

    if best_score is None:
        print("No high score for", difficulty)

    else:
        print("High Score:", best_score)


    # 10. Start game
    secret_number = get_secret_number(max_number)

    attempts = 0
    guess = None

    while attempts < max_attempts:

        guess = get_valid_guess(max_number)
        attempts += 1

        if guess == secret_number:
            break

        elif guess > secret_number:
            print("Too High!")

        else:
            print("Too Low!")

        difference =abs(secret_number-guess)

        if difference <= 5:
            print("very close")
        elif difference <= 15:
            print("getting closer")
        else:
            print("far away")

    # 11. Check game result
    if guess == secret_number:

        print("\nCongratulations,", name)
        print("You guessed the correct number!")
        print("Total attempts:", attempts)


        # 12. Update high score
        if best_score is None or attempts < best_score:

            best_score = attempts
            high_scores[difficulty] = best_score

            player_data = {
                "name": name,
                "high_scores": high_scores
            }

            save_player_data(player_data)

            print("New High Score!")

        else:
            print("Best Score:", best_score)


    else:
        print("\nGame Over!")
        print("Maximum attempts reached.")
        print("The correct number was:", secret_number)

    #pdate statistics
    game_played+=1
    if guess==secret_number:
        game_won+=1
    else:
        game_lost+=1
    player_data={
        "name": name,
        "high_scores":high_scores,
        "game_played":game_played,
        "game_won":game_won,
        "game_lost":game_lost
    }
    save_player_data(player_data)
    print("\n =====PLAYER STATISTICS=====")
    print("GAME PLAYED:",game_played)
    print("GAMED WON:",game_won)
    print("GAME LOST:",game_lost)
    # 13. Play again
    play_again = input("\nPlay again? (yes/no): ").lower()


print("\nThanks for playing!")