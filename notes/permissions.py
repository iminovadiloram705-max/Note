from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Разрешение: пользователь может видеть и изменять только свои заметки
    """
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user
