from django.shortcuts import render
import django.http
import django.urls
import Apps.SudokuApp.logic
import Apps.SudokuApp.models
import Apps.UserApp.models
import django.views.decorators.http
import django.contrib.auth.decorators



@django.contrib.auth.decorators.login_required
def choise_game(request):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        games = Apps.SudokuApp.models.Game.objects.order_by("-date_time_created").filter(user=current_user)
        context = {
            "user": current_user,
            "games": games,
        }
        return render(request, "SudokuApp/choise.html", context)
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def new_game(request):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        level_str = request.POST.get("level", None)
        if level_str is None: raise Exception("Не задан уровень")
        level = int(level_str)
        if level < 1 or level > 80: raise Exception("Недопустимый уровень")
        name_game = request.POST.get("name", None)
        if name_game is None: raise Exception("Название игры не может быть пустым")
        if len(name_game) < 1: raise Exception("Название игры не может быть пустым")
        if len(name_game) > 150: raise Exception("Название игры не может иметь длину более 150 символов")
        if Apps.SudokuApp.models.Game.objects.filter(name=name_game).exists(): raise Exception("Игра с таким названием уже существует")
        (matrix, task) = Apps.SudokuApp.logic.get_random_task_matrix_by_level(level)
        
        new_game_object = Apps.SudokuApp.models.Game()
        new_game_object.user = current_user
        new_game_object.name = name_game
        new_game_object.matrix = Apps.SudokuApp.logic.parse_matrix_to_str(matrix)
        new_game_object.task = Apps.SudokuApp.logic.parse_matrix_to_str(task)
        new_game_object.level = level
        new_game_object.completed = False
        new_game_object.save()

        return django.http.HttpResponseRedirect(django.urls.reverse("SudokuApp:game", kwargs={ "game_id": new_game_object.id }))

    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def game(request, game_id):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        current_game = Apps.SudokuApp.models.Game.objects.get(id=game_id)
        game_moves = Apps.SudokuApp.models.GamerMove.objects.filter(game=current_game)
        if current_game.user != current_user: return render(request, "WebGames2026/403.html", status=403)
        if current_game.completed: raise Exception("Игра завершена")
        context = {
            "user": current_user,
            "game": current_game,
            "matrix": Apps.SudokuApp.logic.parse_str_to_matrix(current_game.task),
            "moves": game_moves,
        }
        return render(request, "SudokuApp/game.html", context)
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def change_move(request, game_id):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        current_game = Apps.SudokuApp.models.Game.objects.get(id=game_id)
        if current_game.user != current_user: return render(request, "WebGames2026/403.html", status=403)
        if current_game.completed: raise Exception("Игра завершена")

        row = int(request.GET.get("row", None))
        column = int(request.GET.get("column", None))
        value = str(request.GET.get("value", None))
        if row < 0 or row > 8 or column < 0 or column > 8: raise Exception("Некорректные значения строки или столбца")
        if len(value) != 1: raise Exception("некорректное новое значение")
        if not value.isdigit(): raise Exception("некорректное новое значение")

        moves = Apps.SudokuApp.models.GamerMove.objects.filter(game=current_game).filter(row=row).filter(column=column)
        if moves.exists(): moves.delete()
        if value != "0":
            new_move = Apps.SudokuApp.models.GamerMove()
            new_move.game = current_game
            new_move.row = row
            new_move.column = column
            new_move.value = value
            new_move.save()
        
        return django.http.HttpResponseRedirect(django.urls.reverse("SudokuApp:game", kwargs={ "game_id": current_game.id }))
    
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def check_game(request, game_id):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        current_game = Apps.SudokuApp.models.Game.objects.get(id=game_id)
        game_moves = Apps.SudokuApp.models.GamerMove.objects.filter(game=current_game)
        if current_game.user != current_user: return render(request, "WebGames2026/403.html", status=403)
        if current_game.completed: raise Exception("Игра завершена")
        incorrect_cells = list()
        matrix = Apps.SudokuApp.logic.parse_str_to_matrix(current_game.matrix)
        for move in game_moves:
            if not str(move.value).isdigit(): continue
            if str(matrix[move.row][move.column]) != str(move.value): incorrect_cells.append(f"{move.row}{move.column}")
        if len(incorrect_cells) == 0:
            if Apps.SudokuApp.logic.check_game_completed(current_game):
                current_game.completed = True
                current_game.save()
                return django.http.HttpResponseRedirect(django.urls.reverse("SudokuApp:choise_game"))
        context = {
            "user": current_user,
            "game": current_game,
            "matrix": Apps.SudokuApp.logic.parse_str_to_matrix(current_game.task),
            "moves": game_moves,
            "incorrect_cells": incorrect_cells,
        }
        return render(request, "SudokuApp/game.html", context)
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def result_game(request, game_id):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        current_game = Apps.SudokuApp.models.Game.objects.get(id=game_id)
        game_moves = Apps.SudokuApp.models.GamerMove.objects.filter(game=current_game)
        if current_game.user != current_user: return render(request, "WebGames2026/403.html", status=403)
        if not current_game.completed: raise Exception("Игра не завершена")
        context = {
            "user": current_user,
            "game": current_game,
            "matrix": Apps.SudokuApp.logic.parse_str_to_matrix(current_game.task),
            "moves": game_moves,
        }
        return render(request, "SudokuApp/game_result.html", context)
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



