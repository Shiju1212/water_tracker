from django.db import models
from django.contrib.auth.models import User

class WaterLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='water_logs')
    amount = models.PositiveBigIntegerField(help_text='ml')
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    constraint = [
        models.UniqueConstraint(fields=['user', 'date'], name='unique_user_date')
    ]
    ordering = ['-date', '-created_at']

def __str__(self):
    return f'{self.user.username} - {self.amount} ml on {self.date}'
