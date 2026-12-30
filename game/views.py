from django.shortcuts import render
from .models import games


# Create your views here.
def game_list(request):
    all_game = games.objects.all()

    return render(request, "game/game.html", {"all_game": all_game})
