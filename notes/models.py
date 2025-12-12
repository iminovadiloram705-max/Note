from django.db import models
from django.contrib.auth.models import User


class Note(models.Model):
    """Модель заметки"""
    
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notes',
        verbose_name='Владелец'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Заметка'
        verbose_name_plural = 'Заметки'
        ordering = ['-created_at']
    
    def str(self):
        return f'{self.title} - {self.owner.username}'