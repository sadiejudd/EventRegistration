from django import forms
from .models import Attendee, Food, Session

class AttendeeForm(forms.ModelForm):
    class Meta:
        model = Attendee
        fields = '__all__'
        labels = {
            "name": "Full Name",
            "email": "Email Address",
            "phoneNum": "Phone Number"
        }

class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = '__all__'
        exclude = ['attendee']
        labels = {
            "sessionName": "Session Time"
        }


class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        fields = '__all__'
        exclude = ['attendee']
        labels = {
            "preferences": "Food Preferences", 
            "restrictions": "Food Restrictions"
        }

