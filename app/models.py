from django.db import models
from django.utils import timezone

# Create your models here.
# login
class login(models.Model):
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    status=models.IntegerField()
    def __str__(self):
        return self.username

#user
class user(models.Model):
    name=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    phno=models.IntegerField()
    email=models.EmailField()
    username=models.CharField(max_length=50)

    def __str__(self):
        return self.email

class PasswordReset(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    token=models.CharField(max_length=4)

#lab
class lab(models.Model):
    name=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    location=models.CharField(max_length=50)
    owner=models.CharField(max_length=50)
    time=models.CharField(max_length=50)
    phno=models.IntegerField()
    email=models.EmailField()
    photo=models.FileField()
    action=models.CharField(max_length=50)
    license=models.FileField()
    username=models.CharField(max_length=50)


    def __str__(self):
        return self.name

#service
class service(models.Model):
    username=models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    test=models.CharField(max_length=40)
    description=models.CharField(max_length=80)
    amount=models.IntegerField()
    def __str__(self):
        return self.test

#booking
class booking(models.Model):
    patient_name=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    dob=models.DateField()
    mobile=models.IntegerField()
    email=models.EmailField()
    appointment_date=models.DateField()
    appointment_time=models.TimeField(default=True)
    prescription=models.FileField()
    test=models.CharField(max_length=50)
    status=models.CharField(max_length=50)
    username=models.CharField(max_length=50)
    name=models.CharField(max_length=50)
    def __str__(self):
        return self.patient_name

#complaint
class complaint(models.Model):
    username = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.IntegerField()
    complaint = models.CharField(max_length=50)
    def __str__(self):
        return self.name

#contact
class contact(models.Model):
     name = models.CharField(max_length=50)
     email = models.EmailField()
     contact_no = models.IntegerField()
     message = models.CharField(max_length=50)
     def __str__(self):
         return self.name

#payment
class payment(models.Model):
    l_name= models.CharField(max_length=50)
    patient_name=models.CharField(max_length=50)
    date = models.DateField(default=timezone.now)
    email = models.EmailField()
    amount = models.IntegerField()
    def __str__(self):
        return self.patient_name

#admin payment
class adpay(models.Model):
    username = models.CharField(max_length=50)
    amount = models.IntegerField()
    date = models.DateField(default=timezone.now)
    l_name = models.CharField(max_length=50)
    def __str__(self):
        return self.l_name
class result(models.Model):
    username = models.CharField(max_length=50)
    patient_name = models.CharField(max_length=50)
    result = models.FileField()
    date = models.DateField(default=timezone.now)
