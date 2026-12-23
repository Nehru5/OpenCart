"""
URL configuration for opencart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from userapp.views import homepage,signup,login,dashboard,logout,profile,profileUpdate,productDetails,quantity,cart,confirm

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",homepage,name="homepage_link"),
    path("signup/",signup,name="signup_link"),
    path("login/",login,name="login_link"),
    path("dashboard/",dashboard,name="dashboard_link"),
    path("logout/",logout,name="logout_link"),
    path("profile/",profile,name="profile_link"),
    path("profileupdate/",profileUpdate,name="profileupdate_link"),
    path("productDetails/<int:id>/",productDetails,name="productDetails_link"),
    path("quantity/<int:id>/",quantity,name="quantity_link"),
    path("cart/",cart,name="cart_link"),
    path("confirm/<int:id>/",confirm,name="confirm_link")
]


urlpatterns = urlpatterns+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
