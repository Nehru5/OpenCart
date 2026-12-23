from django.shortcuts import render,redirect
from django.http import HttpResponse
from userapp.models import User,UserProfile,Product,Category,Cart,Order
from django.contrib.auth.hashers import make_password,check_password
import smtplib

def homepage(request):
  return render(request,"Homepage.html") 


def signup(request):
  if request.method == "POST":
    username = request.POST.get("username")
    firstname = request.POST.get("firstname")
    lastname = request.POST.get("lastname")
    email = request.POST.get("email")
    password = request.POST.get("password")
    
    masked_password = make_password(password)
    User.objects.create(
      username = username,
      firstname=firstname,
      lastname = lastname,
      email = email,
      password = masked_password
    )
    return redirect("login_link")
  return render(request,"Signup.html")


def login(request):
  if request.method=="POST":
    username = request.POST.get("username")
    password = request.POST.get("password")
    
    user = User.objects.filter(username = username).first()
    if user.username == username and check_password(password,user.password):
      request.session["USERID"] = user.id
      request.session["USERNAME"] = user.username
      request.session["EMAIL"] = user.email
      return redirect("dashboard_link")
    else:
      return HttpResponse("Invalid credentials...")
  return render(request,"Login.html")



def dashboard(request):
  if "USERID" not in  request.session:
    return redirect("login_link")
  
  userID = request.session.get("USERID")
  user  = User.objects.get(id = userID) 
  
  products = Product.objects.all()
  
  return render(request,"Dashboard.html",{"user":user,"products":products})



def profile(request):
  userID = request.session.get("USERID")
  # Checking user profile
  userprofile = UserProfile.objects.filter(user_id = userID).first()
  if(userprofile):
    return render(request,"Profile.html",{"userprofile":userprofile})
  else:
    return render(request,"Profile.html",{"message":"Profile not created..."})
    
  

def profileUpdate(request):
  if request.method == "POST":
    bio = request.POST.get("bio")
    phone = request.POST.get("phone")
    city = request.POST.get("city")
    pincode = request.POST.get("pincode")
    state = request.POST.get("state")
    country = request.POST.get("country")
    address = request.POST.get("address")
    profile_pic = request.FILES.get("profile_pic")
    
    # get ID from the session
    userID = request.session.get("USERID")
    # get current user object using ID from the session
    user = User.objects.get(id = userID)
    # check whether profile is created or not
    userprofile = UserProfile.objects.filter(user_id = userID).first()
    
    if(userprofile):
      # get current user profile data for updating
      new_profile = UserProfile.objects.get(user_id = userID)
      new_profile.bio = bio,
      new_profile.phone=phone,
      new_profile.city = city,
      new_profile.pincode = pincode,
      new_profile.state=state,
      new_profile.country = country,
      new_profile.address = address,
      new_profile.profile_pic = profile_pic
      new_profile.save()
    else:
      # Creating new Profile
        UserProfile.objects.create(
          user = user,
          bio = bio,
          phone=phone,
          city = city,
          pincode = pincode,
          state=state,
          country = country,
          address = address,
          profile_pic = profile_pic
          )
    return redirect("profile_link")
  return render(request,"ProfileUpdate.html")


def logout(request):
  request.session.flush()
  return redirect("login_link")


def productDetails(request,id):
  product = Product.objects.get(id = id)
  return render(request,"ProductDetails.html",{"product":product})


def quantity(request,id):
  product = Product.objects.get(id = id)
  userID = request.session.get("USERID")
  user = User.objects.get(id = userID)
  if request.method=="POST":
    cart_quantity = request.POST.get("quantity")
    Cart.objects.create(
      user=user,
      product=product,
      quantity = cart_quantity
    )
    return redirect("cart_link")
  return render(request,"Quantitypage.html",{"product":product})

def cart(request):
  userID = request.session.get("USERID")
  cart = Cart.objects.filter(user_id = userID)
  a = 0
  for i in cart:
    a = i.user.id
  return render(request,"Cartpage.html",{"cart":cart,"a":a})

def confirm(request,id):
  cart = Cart.objects.filter(user_id = id)
  grand_total = 0
  for i in cart:
    grand_total = grand_total+(i.quantity*i.product.price)
  
  return render(request,"Confirmpage.html",{"cart":cart,"grand":grand_total})