from django.urls import path
from .views import game_list, my_action, test_page

urlpatterns = [
    path("list", game_list),
    path("action", my_action),
    path("test", test_page),
]
