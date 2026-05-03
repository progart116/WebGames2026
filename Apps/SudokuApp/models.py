from django.db import models
import Apps.UserApp.models



class Game(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(to=Apps.UserApp.models.User, verbose_name="Пользователь", on_delete=models.PROTECT)
    name = models.CharField("Название игры", max_length=150)
    matrix = models.CharField("Матрица", max_length=100)
    task = models.CharField("Задание", max_length=100)
    level = models.PositiveIntegerField("Уровень")
    date_time_created = models.DateTimeField("Дата и время создания игры", auto_now_add=True)
    completed = models.BooleanField("Завершена", default=False)

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"
        ordering = ["-date_time_created"]
        unique_together = ["user", "name"]

    def __str__(self):
        return f"{self.id}) {self.name} (пользователь {self.user.django_user.username})"



class GamerMove(models.Model):
    id = models.AutoField(primary_key=True)
    game = models.ForeignKey(to=Game, verbose_name="Игра", on_delete=models.PROTECT)
    row = models.PositiveIntegerField("Строка")
    column = models.PositiveIntegerField("Столбец")
    value = models.CharField("Значение", max_length=1)

    class Meta:
        verbose_name = "Ход игрока"
        verbose_name_plural = "Ходы игроков"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) [{self.row}][{self.column}]=[{self.value}] для игры {self.game.name} (пользователь {self.game.user.django_user.username})"





