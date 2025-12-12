from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from .models import Note
from .serializers import NoteSerializer   
from .permissions import IsOwner

class NoteViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с заметками.
    
    list: Получить список всех заметок текущего пользователя
    create: Создать новую заметку
    retrieve: Получить конкретную заметку
    update: Обновить заметку (полностью)
    partial_update: Обновить заметку (частично)
    destroy: Удалить заметку
    """
    
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
    
    def get_queryset(self):
        """Возвращает только заметки текущего пользователя"""
        return Note.objects.filter(owner=self.request.user)
    
    def perform_create(self, serializer):
        """Автоматически устанавливает владельца заметки при создании"""
        serializer.save(owner=self.request.user)
    
    @swagger_auto_schema(
        operation_description='Получить список всех заметок текущего пользователя (с пагинацией)'
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description='Создать новую заметку',
        responses={201: NoteSerializer}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description='Получить конкретную заметку по ID'
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description='Обновить заметку (только владелец)'
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description='Частично обновить заметку (только владелец)'
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description='Удалить заметку (только владелец)'
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)