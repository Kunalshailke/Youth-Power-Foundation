"""YPF URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from YPF import views
from django.conf import settings
from django.conf.urls.static import static
from ContactUs.views import contactaction

urlpatterns = [
    path("admin/", admin.site.urls),
    path('',views.home,name="homepage"),
    path('about/',views.about,name="aboutpage"),
    path('causes/',views.causes,name="causespage"),
    path('contact/',views.contact,name="contactpage1"),
    path('donate/',views.donate,name="donatepage"),
    path('service/',views.service,name="servicepage"),
    path('team/',views.team,name="teampage"),
    path('testimonial/',views.testimonial,name="testimonialpage"),
    path('contactus/',contactaction,name="contactpage1")
]
if settings.DEBUG:
    urlpatterns+= static(settings.MEDIA_URL, document_root= settings.MEDIA_ROOT)