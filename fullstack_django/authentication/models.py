from django.contrib.auth.models import AbstractUser
from django.db import models

#
class User(AbstractUser):
    username = models.CharField(max_length=255, unique=True)
    subscr_data = models.DateField(null=True, blank=True)
    birth_data = models.DateField(null=True, blank=True)
    # avatar = models.ImageField(upload_to='avatars/',null=True, blank=True)
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []


#
# from django.db import models

# # Create your models here.
