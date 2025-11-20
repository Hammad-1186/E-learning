from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=100, verbose_name="Course Title")
    image = models.ImageField(upload_to='course_images/', verbose_name="Course Image")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course', null=False)

    def __str__(self):
        return self.title
