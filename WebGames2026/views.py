import django.contrib.auth.decorators
import django.shortcuts
import django.http
import django.urls
import Apps.UserApp.models

@django.contrib.auth.decorators.login_required
def main_page(request):
    try: return django.shortcuts.render(request, "WebGames2026/main.html", { "user": Apps.UserApp.models.User.objects.get(django_user__username=str(request.user)) })
    except Exception as ex: return django.shortcuts.render(request, "WebGames2026/500.html", { "error": str(ex) }, status=500)


