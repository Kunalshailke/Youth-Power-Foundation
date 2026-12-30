from django.shortcuts import render
from YPFmodel.models import cause
from YPFmodel.models import About
from YPFmodel.models import Team
from YPFmodel.models import Testimonials

def home(request):
    causes=cause.objects.all()
    abouts=About.objects.all()
    team_page=Team.objects.all()
    testimonial_page=Testimonials.objects.all()
    data={
        'causes': causes,
        'abouts': abouts,
        'team_page': team_page,
        'testimonial_page': testimonial_page
    }
    return render(request,"index.html",data)

def about(request):
    abouts=About.objects.all()
    team_page=Team.objects.all()
    data={
        'abouts': abouts,
        'team_page': team_page
    }
    return render(request,"about.html",data)

def causes(request):
    causes=cause.objects.all()
    data={
        'causes': causes
    }
    return render(request,"causes.html",data)

def contact(request):
    return render(request,"contact.html")

def donate(request):
    return render(request,"donate.html")

def service(request):
    abouts=About.objects.all()
    data={
        'abouts': abouts
    }
    return render(request,"service.html",data)

def team(request):
    team_page=Team.objects.all()
    data={
        'team_page': team_page
    }
    return render(request,"team.html",data)

def testimonial(request):
    testimonial_page=Testimonials.objects.all()
    data={
        'testimonial_page': testimonial_page
    }
    return render(request,"testimonial.html",data)