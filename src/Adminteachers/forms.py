from django import forms
from .models import Teachers

class TeachersForm(forms.ModelForm):
    class Meta:
        model = Teachers
        fields = ['name', 'specialization', 'qualification','email', 
                  'facebook_name', 'facebook_link',
                  'instagram_name', 'instagram_link',
                  'youtube_channel_name', 'youtube_link',
                  'linkedin_community', 'linkedin_link',
                  'twitter_name', 'twitter_link',
                  'image']
