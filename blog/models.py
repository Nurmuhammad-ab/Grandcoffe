from django.db import models

# Create your models here.
class Coffe(models.Model):
    name1 = models.CharField(max_length=100)
    name2 = models.CharField(max_length=100)
    text=models.TextField()
    def __str__(self):
        return self.name1
class About(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='about/')
    text1=models.TextField()
    text2 = models.TextField()
    def __str__(self):
        return self.name
class Gallery(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='gallery/')
    def __str__(self):
        return self.name
class Services(models.Model):
    name = models.CharField(max_length=100)
    text=models.TextField()
    img1= models.ImageField(upload_to='services/',null=True, blank=True)
    def __str__(self):
        return self.name
class Coment(models.Model):
    name1 = models.CharField(max_length=100)
    name2 = models.CharField(max_length=100)
    text= models.TextField()
    comments= models.TextField()
    def __str__(self):
        return self.name1
class Contact(models.Model):
    name1=models.CharField(max_length=100)
    name2 = models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.IntegerField()
    massage = models.TextField()
    def __str__(self):
        return self.name1
