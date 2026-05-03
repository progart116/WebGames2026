import Apps.SudokuApp.views
import django.urls

app_name = "SudokuApp"

urlpatterns = [
    django.urls.path('', Apps.SudokuApp.views.choise_game, name="choise_game"),
    django.urls.path('<int:game_id>/', Apps.SudokuApp.views.game, name="game"),
    django.urls.path('new/', Apps.SudokuApp.views.new_game, name="new_game"),
    django.urls.path('<int:game_id>/move', Apps.SudokuApp.views.change_move, name="change_move"),
    django.urls.path('<int:game_id>/check/', Apps.SudokuApp.views.check_game, name="check_game"),
    django.urls.path('<int:game_id>/result/', Apps.SudokuApp.views.result_game, name="result_game"),
]