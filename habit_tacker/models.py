from django.db import models
from users.models import User


class Habit(models.Model):
    name = models.TextField(
        max_length=100,
        verbose_name="Название привычки",
        help_text="Укажите название привычки"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Пользователь",
        blank=True,
        null=True
    )

    place = models.TextField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Место выполнения"
    )

    time = models.TimeField(
        blank=True,
        null=True,
        verbose_name="Время выполнения "
    )

    action = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание привычки"
    )

    pleasant_habit = models.BooleanField(
        default=False,
        verbose_name="Приятная привычка"
    )

    linked_habit = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name="main_habits",
        verbose_name="Связанная привычка"
    )

    frequency = models.PositiveIntegerField(
        default=1,
        blank=True,
        null=True,
        verbose_name="Периодичность выполнения в днях"
    )

    reward = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        verbose_name="Вознаграждение"
    )

    execution_time = models.PositiveIntegerField(
        blank=True,
        null=True,
        verbose_name="Время на выполнения в минутах"
    )

    is_public = models.BooleanField(
        default=False,
        blank=True,
        null=True,
        verbose_name="Публичность"
    )

    def __str__(self):
        return f"Я буду {self.action} в {self.time} в {self.place}"

    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
