from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

from django.core.exceptions import ValidationError

class Teachers(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    email = models.EmailField()
    
    facebook_name = models.CharField(max_length=100, blank=True, null=True)
    facebook_link = models.URLField(blank=True, null=True)
    
    instagram_name = models.CharField(max_length=100, blank=True, null=True)
    instagram_link = models.URLField(blank=True, null=True)
    
    youtube_channel_name = models.CharField(max_length=100, blank=True, null=True)
    youtube_link = models.URLField(blank=True, null=True)
    
    linkedin_community = models.CharField(max_length=100, blank=True, null=True)
    linkedin_link = models.URLField(blank=True, null=True)
    
    twitter_name = models.CharField(max_length=100, blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    
    image = models.ImageField(upload_to='teachers/', blank=False)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teachers', null=False)

    def clean(self):
        # Ensure at least one social media link is provided
        if not any([self.facebook_link, self.instagram_link, self.youtube_link, self.linkedin_link, self.twitter_link]):
            raise ValidationError('At least one social media link must be provided.')

    def __str__(self):
        return self.name
