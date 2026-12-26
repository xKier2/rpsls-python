import random

def name_to_number(name):
    if(name == "rock"):
        return 0
    elif(name == "Spock"):
        return 1
    elif(name == "paper"):
        return 2
    elif(name == "lizard"):
        return 3
    elif(name == "scissors"):
        return 4
    else:
        return "Invalid"

def number_to_name(number):
    if(number == 0):
        return "Rock"
    elif(number == 1):
        return "Spock"
    elif(number == 2):
        return "Paper"
    elif(number == 3):
        return "Lizard"
    elif(number == 4):
        return "Scissors"
    else:
        return "Invalid"

def rpsls(player_choice):
    # first part
    print

    player_number = name_to_number(player_choice)
    cvs_name = number_to_name(player_number)
    print("Player chose:", cvs_name)

    # second part
    comp_number = random.randrange(0, 5)
    comp_choice = number_to_name(comp_number)

    print("Computer chose:", comp_choice)

    # third part
    d = (comp_number - player_number) % 5

    if d == 0:
        print("Player and Computer Tie")
    elif d >= 3:
        print("Player Wins")
    elif d >= 1:
        print("Computer Wins")
    else:
        print("Invalid")    

    print()

rpsls("rock")
rpsls("Spock")
rpsls("paper")
rpsls("lizard")
rpsls("scissors")