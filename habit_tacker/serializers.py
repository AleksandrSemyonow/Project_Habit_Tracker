from rest_framework import serializers
from habit_tacker.models import Habit


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = "__all__"

    def validate(self, data):
        # Дополнительная валидация на уровне сериализатора
        if data.get('pleasant_habit'):
            if data.get('reward') or data.get('linked_habit'):
                raise serializers.ValidationError({
                    'pleasant_habit': 'У приятной привычки не может быть вознаграждения или связанной привычки'
                })
        return data
