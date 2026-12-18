from django.contrib import admin
from userapp.models import User,UserProfile,Category,Product

admin.site.register(User)
admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Product)
