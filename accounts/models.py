from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    ]


    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')

    def is_teacher_or_admin(self):
        return self.role in ('teacher', 'admin') or self.is_superuser
