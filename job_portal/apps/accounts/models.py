from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    
    ROLE_CHOICES = (
        ('job_seeker', 'Job Seeker'),
        ('recruiter', 'Recruiter')
    )
    
    role = models.CharField(max_length=30, choices=ROLE_CHOICES)
    profile_img = models.ImageField(blank=False, null=True, upload_to='profile/')
    
    
    def __str__(self):
       return self.username 