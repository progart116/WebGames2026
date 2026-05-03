from django.contrib import admin
import Apps.UserApp.models

@admin.register(Apps.UserApp.models.User)
class User(admin.ModelAdmin):
    list_display = ['id', 'django_user__username', 'surname', 'firstname', 'secondname', 'email']
    list_display_links = ['id', 'django_user__username', 'surname', 'firstname', 'secondname', 'email']
    readonly_fields = ['register_time']
    ordering = ['id']
    search_fields = ['surname', 'firstname', 'secondname', 'django_user__username']
    search_help_text = "Поиск по ФИО и логину"
