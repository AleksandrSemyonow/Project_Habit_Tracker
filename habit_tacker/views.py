from rest_framework import viewsets, permissions
from habit_tacker.models import Habit
from habit_tacker.serializers import HabitSerializer
from habit_tacker.paginators import CustomPageNumberPagination


class HabitViewSet(viewsets.ModelViewSet):
    """Представление для привычки"""

    queryset = Habit.objects.all()
    serializer_class = HabitSerializer
    pagination_class = CustomPageNumberPagination

    def get_queryset(self):
        # Публичные привычки доступны всем
        public_habits = Habit.objects.filter(is_public=True)

        # Привычки текущего пользователя
        user_habits = self.request.user.habits.all()

        # Объединяем и удаляем дубликаты
        return (public_habits | user_habits).distinct()

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user
        )  # Устанавливаем текущего пользователя как создателя привычки
