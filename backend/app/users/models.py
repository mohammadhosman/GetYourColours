from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    '''
    When a user is initially created, I want just the email, username, and
    password to be mandatory. They can add their first name and last name
    to their profile later on.
    '''
    username = models.CharField(max_length=30, null=False, blank=False, unique=True)
    email = models.EmailField(null=False, blank=False, unique=True)
    first_name = models.CharField(max_length=30, null=True, blank=True)
    last_name = models.CharField(max_length=30, null=True, blank=True)
    published_date = models.DateTimeField(auto_now_add=True)
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username