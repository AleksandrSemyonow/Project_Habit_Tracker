from rest_framework import permissions
from habit_tacker.models import Habit


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj: Habit):
        # Для публичных привычек разрешаем только GET-запросы
        if obj.is_public and request.method in permissions.SAFE_METHODS:
            return True

        # Для владельца разрешаем все операции
        return obj.user == request.user


class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj: Habit):
        return obj.user == request.user
