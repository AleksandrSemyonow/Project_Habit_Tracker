from rest_framework import serializers


class HabitsValidator:
    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        if value["pleasant_habit"]:
            if value["linked_habit"] or value["reward"]:
                raise serializers.ValidationError(
                    "У приятной привычки не может быть связанной привычки или вознаграждения")
            if value["linked_habit"] and value["reward"]:
                raise serializers.ValidationError(
                    "Может быть связанная привычка или вознаграждение")
            if value["execution_time"] > 2:
                raise serializers.ValidationError(
                    "Длительность привычки не может превышать 2 минуты")
            if not value["linked_habit"].pleasant_habit:
                raise serializers.ValidationError(
                    "Связанные привычки = приятные привычки")
