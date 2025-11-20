# In models.py
from django.db import models
from django.contrib.auth.models import User

from Admincourses.models import Course

class UserProfile(models.Model):
    USER_TYPE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    registered_courses = models.ManyToManyField(Course, blank=True)  # Allow students to register for courses

    def __str__(self):
        return self.user.username
