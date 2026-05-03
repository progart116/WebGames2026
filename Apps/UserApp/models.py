from django.db import models
import django.contrib.auth.models

class User(models.Model):
    id = models.AutoField(primary_key=True)
    django_user = models.OneToOneField(to=django.contrib.auth.models.User, verbose_name='Пользователь Django', on_delete=models.PROTECT)
    surname = models.CharField('Фамилия', max_length=150)
    firstname = models.CharField('Имя', max_length=150)
    secondname = models.CharField('Отчество', max_length=150)
    email = models.CharField('Адрес эл. почты', max_length=150)
    register_time = models.DateTimeField("Дата и время регистации", auto_now_add=True)

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) {self.surname} {self.firstname} {self.secondname} ({self.django_user.username})"
