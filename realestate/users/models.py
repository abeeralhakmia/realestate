from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.urls import reverse
# Create your models here.
class User(AbstractUser):
   photo=models.CharField(max_length=200,null=True,blank=True)
   phone_number=models.CharField(max_length=200,null=True,blank=True)
   adress=models.CharField(max_length=200,null=True,blank=True)
   email=models.EmailField(unique=True) #جعل الايميل فريد ولا يتكرر
   is_vendor=models.BooleanField(default=False)

   USERNAME_FIELD ='email'  # اخبار جانغو ان الايميل هو اليوز نيم لتسجيل الدخول
   REQUIRED_FIELDS=['username']   #الحقول المطلوبة عند انشاء SUPERUSER بالاضافة للايميل
   ##كتابة الاولى دون التانية رح يعي خطأ

class VendorApplication(models.Model):
   STATUS_CHOICES=(
      ('pending','Pending Review'),
      ('approved','approved'),
      ('rejected','rejected'),
   )
   user=models.ForeignKey(settings.AUTH_USER_MODEL , on_delete=models.CASCADE,related_name='vendor_applications' )
   agency_name=models.CharField(max_length=150,verbose_name='Agency/Trade Name')
   commercial_registration=models.CharField(max_length=150,verbose_name='Commercial Registration Number/Tax ID',null=True,blank=True)
   phone_number=models.CharField(max_length=50,verbose_name='Business Phone Number')
   business_address=models.CharField(max_length=250,verbose_name='Office/Agency Address')
   website_url=models.URLField(max_length=200,verbose_name='Website/Social Media Link',blank=True, null=True)
   years_of_experience=models.PositiveIntegerField(verbose_name='years of Experience in Real Estate',default=0)
   #تفاصيل اضافية عن المحفظة والخبرة 
   about_agency=models.TextField(verbose_name='Detailed agency profile& Strategy')
   #الوثائق الرسمية
   supporting_document=models.FileField(upload_to='vendors/docs/', help_text='Upload Company License,ID,or Tax Card')
   status=models.CharField(max_length=15,choices=STATUS_CHOICES,default='pending')
   created_at=models.DateTimeField(auto_now_add=True)
   def __str__(self):
      return f"Application by {self.user.email}-{self.agency_name}"
   def save(self,*args,**kwargs):
      #التحقق مم اذا كان الطلب تمت الموافقة عليه
      if self.status=='approved':
         user=self.user
         if not user.is_vendor:
            user.is_vendor=True
            user.save() #حفظ المستخدم مباشرة ليصبح بائع
            #اذا تم رفض الطلب يمكنك اختيار الغاء خاصية البائع او تركها حسب منطق مشروعك                                               
         elif self.status=='rejected':
            user=self.user
            user.is_vendor=False
            user.save()
         
         super().save(*args,**kwargs) # تنفيذ دالة الحفظ الاساسية لجانغو
  
   
      