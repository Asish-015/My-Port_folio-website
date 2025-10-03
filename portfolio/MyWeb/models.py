from django.db import models
class Contacts(models.Model):
    Name=models.CharField(max_length=30)
    Email=models.EmailField(max_length=30)
    Content=models.CharField(max_length=200)

# Create your models here.
