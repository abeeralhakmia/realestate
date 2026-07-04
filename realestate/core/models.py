from django.db import models

# Create your models here.
class ContactUs(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    subject=models.CharField(max_length=100)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.email 
    

#1
# class IndexPage(models.Model):
#     email=models.EmailField()