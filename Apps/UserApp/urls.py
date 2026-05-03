import Apps.UserApp.views
import django.urls

app_name = "UserApp"

urlpatterns = [
    django.urls.path('login/', Apps.UserApp.views.login, name="login"),
    django.urls.path('login/send/', Apps.UserApp.views.login_send, name="login_send"),
    django.urls.path('logout/', Apps.UserApp.views.logout, name="logout"),
    django.urls.path('registration/', Apps.UserApp.views.registration, name="registration"),
    django.urls.path('registration/send/', Apps.UserApp.views.registration_send, name="registration_send"),
    django.urls.path('', Apps.UserApp.views.profile, name="profile"),
    django.urls.path('change/', Apps.UserApp.views.change_user_data, name="change_user_data"),
    django.urls.path('change/send/', Apps.UserApp.views.change_user_data_send, name="change_user_data_send"),
    django.urls.path('change_pwd/', Apps.UserApp.views.change_password, name="change_password"),
    django.urls.path('change_pwd/send/', Apps.UserApp.views.change_password_send, name="change_password_send"),
]