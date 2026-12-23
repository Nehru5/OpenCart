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
  
  
class Category(models.Model):
  name = models.CharField(max_length=100)
  
  def __str__(self):
    return self.name
  
class Product(models.Model):
  category = models.ForeignKey(Category,on_delete=models.CASCADE)
  name = models.CharField(max_length=200)
  price = models.DecimalField(max_digits=10,decimal_places=2)
  unit = models.CharField(max_length=20)
  description = models.TextField()
  supplier = models.CharField(max_length=200)
  stock = models.PositiveIntegerField()
  product_image = models.ImageField(upload_to="products/", null=True)
  
  def __str__(self):
    return self.name
  
  
class Cart(models.Model):
  user = models.ForeignKey(User,on_delete=models.CASCADE)
  product = models.ForeignKey(Product,on_delete=models.CASCADE)
  quantity = models.PositiveIntegerField()
  dateOfAdding = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return f"{self.user.firstname} Ordered {self.product.name}"
  
  
class Order(models.Model):
  cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
  grandTotal = models.DecimalField(max_digits=10,decimal_places=2,default=0)
  orderDate = models.DateTimeField(auto_now_add=True)
  status = models.BooleanField(default=False)
  
  def __str__(self):
    return f"{self.cart.user.username} Order"
  