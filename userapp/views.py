from django.shortcuts import render,redirect
from django.http import HttpResponse
from userapp.models import User,UserProfile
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
  
  return render(request,"Dashboard.html",{"user":user})



def profile(request):
  userID = request.session.get("USERID")
  userprofile = UserProfile.objects.get(user_id = userID)
  return render(request,"Profile.html",{"userprofile":userprofile})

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
    
    userID = request.session.get("USERID")
    
    user = User.objects.get(id = userID)
    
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