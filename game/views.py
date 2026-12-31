from django.shortcuts import render, HttpResponse
from .models import games
from django.db.models import Count, Avg, Sum


# Create your views here.
def game_list(request):
    all_game = games.objects.all()[0:10]

    return render(request, "game/game.html", {"all_game": all_game})


def my_action(request):
    # offer_Game = games(title="LEGO BATMAN", price=30, caption="new off", gener="lego")
    # offer_Game.save()

    # games.objects.create(title="LEGO BATMAN", price=30, caption="new off", gener="lego")

    # offer_Game = games.objects.get(title="DOOM")
    # offer_Game.title = "DOOM eternall"
    # offer_Game.save()

    # offer_Game = games.objects.get(title="DOOM eternall")
    # offer_Game.delete()

    return HttpResponse("salam")


def test_page(request):

    # count = games.objects.aggregate(total=Count("id"))

    # return HttpResponse(count["total"])

    # avg = games.objects.aggregate(total=Avg("price"))

    # return HttpResponse(avg["total"])
    sum = games.objects.aggregate(total=Sum("price"))
    return HttpResponse(sum["total"])
