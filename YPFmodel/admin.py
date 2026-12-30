from django.contrib import admin
from YPFmodel.models import cause
from YPFmodel.models import About
from YPFmodel.models import Team
from YPFmodel.models import Testimonials

class AuthorCause(admin.ModelAdmin):
    data=('top_heading','heading','para','causeimg')
admin.site.register(cause,AuthorCause)


class AuthorAbout(admin.ModelAdmin):
    data=('heading','para','serviceimg')
admin.site.register(About,AuthorAbout)

class AuthorTeam(admin.ModelAdmin):
    data=('name','designation','fbicon','twittericon','instaicon','teamimg')
admin.site.register(Team,AuthorTeam)

class AuthorTestimonials(admin.ModelAdmin):
    data=('para','name','testimg')
admin.site.register(Testimonials,AuthorTestimonials)

# Register your models here.
