from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    username = None

    email = models.EmailField(
        unique=True,
        verbose_name="email",
        help_text="Укажите адрес вашей почты"
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        verbose_name="Номер телефона"
    )

    citi = models.CharField(
        max_length=70,
        blank=True,
        null=True,
        verbose_name="Город"
    )

    avatar = models.ImageField(
        upload_to="users/avatars",
        blank=True,
        null=True,
        verbose_name="Аватарка"
    )

    tg_chat_id = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Телеграмм chat id"
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"{self.email}"

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
