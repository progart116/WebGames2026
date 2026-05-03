import django.forms



class Auth(django.forms.Form):
    login = django.forms.CharField(label="Логин", max_length=150, required=True, widget=django.forms.TextInput())
    password = django.forms.CharField(label="Пароль", max_length=25, required=True, widget=django.forms.PasswordInput())



class Profile(django.forms.Form):
    surname = django.forms.CharField(label="Фамилия", max_length=150, required=True, widget=django.forms.TextInput(attrs={ "readonly": True }))
    firstname = django.forms.CharField(label="Имя", max_length=150, required=True, widget=django.forms.TextInput(attrs={ "readonly": True }))
    secondname = django.forms.CharField(label="Отчество", max_length=150, required=True, widget=django.forms.TextInput(attrs={ "readonly": True }))
    login = django.forms.CharField(label="Логин", max_length=150, required=True, widget=django.forms.TextInput(attrs={ "readonly": True }))
    email = django.forms.CharField(label="Адрес эл. почты", max_length=150, required=True, widget=django.forms.TextInput(attrs={ "readonly": True }))



class Registration(django.forms.Form):
    login = django.forms.CharField(label="Логин", max_length=150, required=True)
    password = django.forms.CharField(label="Пароль", min_length=4, max_length=30, required=True, widget=django.forms.PasswordInput())
    surname = django.forms.CharField(label="Фамилия", max_length=150, required=True)
    firstname = django.forms.CharField(label="Имя", max_length=150, required=True)
    secondname = django.forms.CharField(label="Отчество", max_length=150, required=True)
    email = django.forms.CharField(label="E-mail", max_length=150, required=True, widget=django.forms.EmailInput())



class ChangeUserData(django.forms.Form):
    surname = django.forms.CharField(label="Фамилия", max_length=150, required=True, widget=django.forms.TextInput())
    firstname = django.forms.CharField(label="Имя", max_length=150, required=True, widget=django.forms.TextInput())
    secondname = django.forms.CharField(label="Отчество", max_length=150, required=True, widget=django.forms.TextInput())
    email = django.forms.CharField(label="Адрес эл. почты", max_length=150, required=True, widget=django.forms.EmailInput())



class ChangePassword(django.forms.Form):
    old_password = django.forms.CharField(label="Старый пароль", min_length=4, max_length=30, required=True, widget=django.forms.PasswordInput())
    new_password = django.forms.CharField(label="Новый пароль", min_length=4, max_length=30, required=True, widget=django.forms.PasswordInput())
    confirm_password = django.forms.CharField(label="Подтверждение пароля", min_length=4, max_length=30, required=True, widget=django.forms.PasswordInput())
 



