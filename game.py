import random
def get_choices():
    player_choice =  input("Enter a choice (rock,paper,scirrors):").lower()
    options = ["rock","paper","scissors"]
    computer_choice = random.choice(options)
    choices = { "players": player_choice , "computer": computer_choice}
    return choices

def check_win(player , computer):
    print(f"you chose {player} and the computer chose {computer}")
    if player == computer :
        return "Its a tie!"
    elif player == "rock":
        if computer == "scissors":
            return "Rock strikes the scissor! you win!"
        else:
            return "Paper covers the rock! you lose."
    elif player == "paper":
        if computer == "rock":
            return " Paper covers the rock! you win!"
        else:
            return "Scissor cuts the paper! you lose."
    elif player == "scissors":
        if computer == "paper":
            return " Scissor cuts the paper! you win!"
        else:
            return "Rock strikes the scissor! you lose."

choices = get_choices()
result = check_win( choices["players"] , choices["computer"])
print(result)
