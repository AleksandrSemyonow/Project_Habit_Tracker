from rest_framework import serializers
from habit_tacker.models import Habit
from habit_tacker.validators import HabitsValidator


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = "__all__"
        validators = [HabitsValidator]
