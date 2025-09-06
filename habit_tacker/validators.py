from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from habit_tacker.models import Habit


def validate_linked_or_reward(habit):
    if habit.linked_habit and habit.reward:
        raise ValidationError(_('Нельзя одновременно указывать связанную привычку и вознаграждение'))


def validate_execution_time(habit):
    if habit.execution_time > 120:
        raise ValidationError(_('Время выполнения не может превышать 120 секунд'))


def validate_linked_habit(habit):
    if habit.linked_habit:
        if not habit.linked_habit.pleasant_habit:
            raise ValidationError(_('Связанные привычки должны быть приятными'))


def validate_pleasant_habit(habit):
    if habit.pleasant_habit:
        if habit.reward or habit.linked_habit:
            raise ValidationError(_('У приятной привычки не может быть вознаграждения или связанной привычки'))


def validate_frequency(habit):
    if habit.frequency < 1 or habit.frequency > 7:
        raise ValidationError(_('Частота выполнения должна быть от 1 до 7 дней'))
