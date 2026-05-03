from django.shortcuts import render
import Apps.UserApp.models
import django.contrib.auth.decorators
import django.views.decorators.http
import django.http
import django.urls
import Apps.UserApp.forms
import django.contrib.auth.models



def login(request, error_message=""):
    try:
        if request.user.is_authenticated: return django.http.HttpResponseRedirect(django.urls.reverse("main_page"))
        context = { 
            "decorator_redirect": request.GET.get("next", request.POST.get("decorator_redirect", django.urls.reverse("main_page"))),
            "error_message": error_message,
            "form": Apps.UserApp.forms.Auth()
        } 
        return render(request, "UserApp/login.html", context)
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.views.decorators.http.require_http_methods(["POST"])
def login_send(request):
    current_user = None
    try:
        if request.user.is_authenticated: django.contrib.auth.logout(request)
        form = Apps.UserApp.forms.Auth(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")
        user_login = form.cleaned_data["login"]
        password = form.cleaned_data["password"]

        if not django.contrib.auth.models.User.objects.filter(username=user_login).exists(): raise Exception("Пользователь не существует")
        if not Apps.UserApp.models.User.objects.filter(django_user__username=user_login).exists(): raise Exception("Пользователь не найден")
        
        authenticate_user = django.contrib.auth.authenticate(request, username=user_login, password=password)
        if authenticate_user:
            django.contrib.auth.login(request, authenticate_user)
            return django.http.HttpResponseRedirect(request.POST['decorator_redirect'])
        else: raise Exception("Неверный пароль")

    except Exception as ex: return login(request, str(ex))



def logout(request):
    if request.user.is_authenticated: django.contrib.auth.logout(request)
    return django.http.HttpResponseRedirect(django.urls.reverse("UserApp:login"))



def registration(request, error_message=""):
    try:
        if request.user.is_authenticated: django.contrib.auth.logout(request)
        context = { 
            "form": Apps.UserApp.forms.Registration(), 
            "error_message": error_message,  
        }
        return render(request, "UserApp/registration.html", context)    
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.views.decorators.http.require_http_methods(["POST"])
def registration_send(request):
    try:
        form = Apps.UserApp.forms.Registration(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")
        
        login = form.cleaned_data["login"]
        password = form.cleaned_data["password"]
        if django.contrib.auth.models.User.objects.filter(username=login).exists(): raise Exception("Пользователь с таким именем уже существует")
        django_user = django.contrib.auth.models.User.objects.create_user(username=login, password=password)
        
        user = Apps.UserApp.models.User()
        user.surname = form.cleaned_data["surname"]
        user.firstname = form.cleaned_data["firstname"]
        user.secondname = form.cleaned_data["secondname"]
        user.email = form.cleaned_data["email"]
        user.django_user = django_user
        user.save()

        return django.http.HttpResponseRedirect(django.urls.reverse("UserApp:login"))
    
    except Exception as ex: return registration(request, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def profile(request):
    try: 
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        form_values = {
            "surname": current_user.surname,
            "firstname": current_user.firstname,
            "secondname": current_user.secondname,
            "login": current_user.django_user.username,
            "email": current_user.email,
        }
        form = Apps.UserApp.forms.Profile(form_values)
        return render(request, "UserApp/profile.html", { "user": current_user, "form": form })
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def change_user_data(request, error_message=""):
    try: 
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        form_values = {
            "surname": current_user.surname,
            "firstname": current_user.firstname,
            "secondname": current_user.secondname,
            "email": current_user.email,
        }
        form = Apps.UserApp.forms.ChangeUserData(form_values)
        return render(request, "UserApp/change_user_data.html", { "user": current_user, "form": form, "error_message": error_message })
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def change_user_data_send(request):
    try:
        user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        form = Apps.UserApp.forms.ChangeUserData(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")
        user.surname = form.cleaned_data["surname"]
        user.firstname = form.cleaned_data["firstname"]
        user.secondname = form.cleaned_data["secondname"]
        user.email = form.cleaned_data["email"]
        user.save()
        return profile(request)
    except Exception as ex: return change_user_data(request, error_message=f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def change_password(request, error_message=""):
    try: 
        form = Apps.UserApp.forms.ChangePassword()
        return render(request, "UserApp/change_password.html", { "form": form, "error_message": error_message })
    except Exception as ex: return render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def change_password_send(request):
    try:
        current_user = Apps.UserApp.models.User.objects.get(django_user__username=str(request.user))
        form = Apps.UserApp.forms.ChangePassword(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")
        old_password = form.cleaned_data["old_password"]
        new_password = form.cleaned_data["new_password"]
        confirm_password = form.cleaned_data["confirm_password"]
        
        if not django.contrib.auth.models.User.check_password(current_user.django_user, old_password): raise Exception("Неверный старый пароль")
        if str(new_password) != str(confirm_password): raise Exception("Новые пароли не совпадают")
        current_user.django_user.set_password(str(new_password))
        current_user.django_user.save()
        return profile(request)
    
    except Exception as ex: return change_password(request, error_message=f"Ошибка: {str(ex)}")


