from django.contrib import admin
import Apps.SudokuApp.models

@admin.register(Apps.SudokuApp.models.Game)
class Game(admin.ModelAdmin):
    list_display = ['id', 'name', 'user__django_user__username', 'level', 'date_time_created', 'completed']
    list_display_links = ['id', 'name', 'user__django_user__username', 'level', 'date_time_created', 'completed']
    readonly_fields = ['date_time_created']
    list_filter = ('completed',)
    ordering = ['-date_time_created']

@admin.register(Apps.SudokuApp.models.GamerMove)
class GamerMove(admin.ModelAdmin):...
    # list_display = ['id', 'user__django_user__username', 'level', 'date_time_created', 'completed']
    # list_display_links = ['id', 'user__django_user__username', 'level', 'date_time_created', 'completed']
    # readonly_fields = ['date_time_created']
    # list_filter = ('completed',)
    # ordering = ['-date_time_created']


