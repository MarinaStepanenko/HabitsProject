from django.db.models import Q
from rest_framework import viewsets, permissions
from rest_framework.pagination import PageNumberPagination

from habits.models import Habit
from habits.permissions import IsOwnerOrReadOnly
from habits.serializers import HabitSerializer


class HabitPagination(PageNumberPagination):
    page_size = 5


class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    pagination_class = HabitPagination
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        # Свои привычки + публичные привычки других пользователей.
        return Habit.objects.filter(
            Q(user=self.request.user) | Q(is_public=True)
        ).distinct().order_by("id")


    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
