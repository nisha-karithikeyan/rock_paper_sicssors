from django.shortcuts import render
import random

def rps_game(request):
    result = ""
    player = ""
    computer = ""
    greet_user = False

    # Greet the user only on their first visit (using session)
    if not request.session.get("has_played"):
        greet_user = True
        request.session["has_played"] = True

    if request.method == "POST":
        player = request.POST.get("choice")
        # Randomly choose move for computer
        computer = random.choice(["rock", "paper", "scissors"])

        # Compare choices and select result
        if player == computer:
            result = "It's a tie!"
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            result = "You win!"
        else:
            result = "You lose!"

    # Context to render in template—includes 'range' for stars
    context = {
        "result": result,
        "player": player,
        "computer": computer,
        "greet_user": greet_user,
        "range": range(50),     # Used for 50 random stars in background
    }

    return render(request, "game.html", context)
