from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from habit_tacker.models import Habit
from users.models import User


class HabitsTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="test@mail.ru", password='DXB')
        self.habit = Habit.objects.create(
            user=self.user, place="Home", time="12:00:00", action="Зарядка", execution_time=40
        )
        self.client.force_authenticate(user=self.user)

    def test_habits_retrieve(self):
        url = reverse("habit_tacker:habits_retrieve", args=(self.habit.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("place"), self.habit.place)

    def test_habits_create(self):
        url = reverse("habit_tacker:habits_create",)

        data = {
            "name": "Утренняя зарядка ",
            "place": "Home",
            "time": "12:00:00",
            "action": "Зарядка",
            "execution_time": 40,
        }

        response = self.client.post(url, data)

        if response.status_code == 400:
            print(response.data)  # выведем ошибки валидации

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Habit.objects.count(), 2)

        print(response.json())

    def test_habits_update(self):
        url = reverse("habit_tacker:habits_update", args=(self.habit.pk,))
        data = {
            "place": "Work",
        }
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Habit.objects.get(pk=self.habit.pk).place, "Work")

    def test_habits_delete(self):
        url = reverse("habit_tacker:habits_delete", args=(self.habit.pk,))
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Habit.objects.all().count(), 0)

    def test_habits_list(self):
        url = reverse(
            "habit_tacker:habits_list",
        )
        response = self.client.get(url)
        data = response.status_code
        print(data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
