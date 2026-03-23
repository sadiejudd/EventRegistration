from django.contrib import admin
from .models import Attendee, Session, Food

# Register your models here.

admin.site.register(Attendee)
admin.site.register(Session)
admin.site.register(Food)
