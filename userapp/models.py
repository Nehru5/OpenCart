from django.db import models

class User(models.Model):
  username = models.CharField(max_length=200)
  firstname = models.CharField(max_length=200)
  lastname = models.CharField(max_length=100)
  email =  models.EmailField()
  password = models.CharField(max_length=50)
  createdAt = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return self.username
  
class UserProfile(models.Model):
  user = models.OneToOneField(User,on_delete=models.CASCADE)
  bio = models.TextField()
  phone = models.CharField(max_length=50)
  city = models.CharField(max_length=100)
  pincode = models.CharField(max_length=50)
  state = models.CharField(max_length=100)
  country = models.CharField(max_length=100)
  address = models.TextField()
  profile_pic = models.ImageField(upload_to="users/" ,null=True)
  
  
  def __str__(self):
    return self.user.username