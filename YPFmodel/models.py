from django.db import models

class cause(models.Model):
    top_heading=models.CharField(max_length=50,default="True")
    heading=models.CharField(max_length=50,default="True")
    para=models.CharField(max_length=500,default="True")
    causeimg = models.FileField(upload_to = "cause/", max_length=250, null=True, default= None)

class About(models.Model):
    heading=models.CharField(max_length=50,default="True")
    para=models.CharField(max_length=500,default="True")
    serviceimg = models.FileField(upload_to = "About/", max_length=250, null=True, default= None)

class Team(models.Model):
    name=models.CharField(max_length=50,default="True")
    designation=models.CharField(max_length=50,default="True")
    fbicon=models.CharField(max_length=100,default="True")
    twittericon=models.CharField(max_length=100,default="True")
    instaicon=models.CharField(max_length=100,default="True")
    teamimg = models.FileField(upload_to = "Team/", max_length=250, null=True, default= None)
    
class Testimonials(models.Model):
    para=models.CharField(max_length=500,default="True")
    name=models.CharField(max_length=50,default="True")
    testimg = models.FileField(upload_to = "Testimonials/", max_length=250, null=True, default= None)
# Create your models here.
