from django.shortcuts import render,redirect
from django.http import HttpResponse
from userapp.models import User,UserProfile
from django.contrib.auth.hashers import make_password,check_password
import smtplib

def homepage(request):
  return render(request,"Homepage.html") 


def signup(request):
  return render(request,"Signup.html")


def login(request):
  return render(request,"Login.html")