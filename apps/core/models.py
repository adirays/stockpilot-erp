from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('manager', 'Manager'),
        ('warehouse', 'Warehouse Staff'),
        ('sales', 'Sales Staff'),
    ]
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='warehouse')
    is_approver = models.BooleanField(default=False)

    def __str__(self):
        return self.username
