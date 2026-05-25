from django.contrib import admin
from .models import Properties,PropertyType,Cartegory,PropertyImage,PropertyDetails
# Register your models here.
admin.site.register(Cartegory)
admin.site.register(Properties)
admin.site.register(PropertyType)
admin.site.register(PropertyImage)
admin.site.register(PropertyDetails)