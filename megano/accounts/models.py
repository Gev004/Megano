from django.contrib.auth.models import User
from django.db import models

# Create your models here.
def profile_avatar_dir_path(instance, filename):
    username = instance.user.username if instance.user else 'unknown'
    return f"profile/{username}/{filename}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to=profile_avatar_dir_path, null=True, blank=True)
    fullname = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=120)
    email = models.EmailField()