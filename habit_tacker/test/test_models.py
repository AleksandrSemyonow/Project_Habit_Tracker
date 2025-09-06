from django.test import TestCase
from django.core.exceptions import ValidationError
from habit_tacker.models import Habit
from users.models import User


class HabitModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(email='test@example.com')
        self.pleasant_habit = Habit.objects.create(
            user=self.user,
            place="Дом",
            time="08:00:00",
            action="Чтение книги",
            pleasant_habit=True,
            execution_time=120
        )

    def test_habit_creation(self):
        habit = Habit.objects.create(
            user=self.user,
            place="Офис",
            time="10:00:00",
            action="Пить воду",
            execution_time=60,
            frequency=3
        )
        self.assertEqual(habit.__str__(), "Я буду Пить воду в 10:00:00 в Офис")

    def test_habit_validation(self):
        with self.assertRaises(ValidationError):
            habit = Habit(
                user=self.user,
                place="Парк",
                time="09:00:00",
                action="Прогулка",
                linked_habit=self.pleasant_habit,
                reward="Шоколадка",
                execution_time=150
            )
            habit.full_clean()

    def test_pleasant_habit_constraints(self):
        with self.assertRaises(ValidationError):
            habit = Habit(
                user=self.user,
                place="Дом",
                time="20:00:00",
                action="Просмотр сериала",
                pleasant_habit=True,
                linked_habit=self.pleasant_habit,
                execution_time=90
            )
            habit.full_clean()
