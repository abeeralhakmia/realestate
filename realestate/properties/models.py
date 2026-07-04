from django.db import models
from django.conf import settings
# Create your models here.
class Cartegory(models.Model):
  #1
   x=[
       ('student','student'),
       ('family','family'),
   ]
   name=models.CharField(max_length=300,choices=x)     
   def __str__(self):
        return self.name


class PropertyType(models.Model):
    name=models.CharField(max_length=200)
    def __str__(self):
         return self.name



class Properties(models.Model):
    title=models.CharField(max_length=50)
    description=models.TextField()
    price=models.DecimalField(max_digits=2,decimal_places=2)
    category=models.ForeignKey(Cartegory,on_delete=models.CASCADE )
    propert_type=models.ForeignKey(PropertyType,on_delete=models.CASCADE)
    # adresss=models.CharField(max_length=100)
    # distance_from_center=models.BooleanField(default=True)
    # main_image=models.ImageField(upload_to='media\properties')
    # owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    def __str__(self):
         return self.title

class PropertyImage(models.Model):
    image=models.ImageField(upload_to='media\properties')
    property=models.ForeignKey(Properties,on_delete=models.CASCADE)


    #3
class PropertyDetails(models.Model):
        x=[
            ('ground','ground'),
            ('petch','petch'),
        ]
        accessories=models.CharField(max_length=200,choices=x)
        property=models.ForeignKey(Properties, on_delete=models.CASCADE)