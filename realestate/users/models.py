from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class CustomUser(AbstractUser):
    phone=models.CharField(max_length=100)
    profile_image=models.ImageField(upload_to='media\profiles')
    is_owner=models.BooleanField(default=False)

    def __str__(self):
        return self.username
    

