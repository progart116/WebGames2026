from django.contrib import admin
from django.urls import path
import WebGames2026.views
import django.urls
import WebGames2026.settings
import django.conf.urls.static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',  WebGames2026.views.main_page, name="main_page"),
    path('sudoku/', django.urls.include("Apps.SudokuApp.urls")),
    path('user/', django.urls.include("Apps.UserApp.urls")),
]

urlpatterns += django.conf.urls.static.static(WebGames2026.settings.MEDIA_URL, document_root=WebGames2026.settings.MEDIA_ROOT)
urlpatterns += django.conf.urls.static.static(WebGames2026.settings.STATIC_URL, document_root=WebGames2026.settings.STATICFILES_DIRS[0])