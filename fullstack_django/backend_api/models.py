from django.db import models

class UserAPI(models.Model):
        userStatus = models.CharField(max_length=10)
        userID = models.CharField(max_length=10)
        userImage = models.CharField(max_length=100)
        name = models.CharField(max_length=20)
        lastName =  models.CharField(max_length=20)
        gender = models.CharField(max_length=10)
        dateBirth = models.CharField(max_length=15)
        email = models.CharField(max_length=35)

# Create your models here.
