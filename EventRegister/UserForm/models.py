from django.db import models

# Create your models here.

class Attendee(models.Model):
    name = models.CharField(max_length = 100)
    email = models.EmailField()
    phoneNum = models.CharField(max_length = 10)


class Session(models.Model):
    SESSION_CHOICES =[
        ('10:00 AM', '10:00 AM'),
        ('12:00 PM', '12:00 PM'),
        ('1:30 PM', '1:30 PM'),
        ('3:30 PM', '3:30 PM'),
        ('5:00 PM', '5:00 PM'),
        ('7:00 PM', '7:00 PM'),   
    ]


    sessionName = models.CharField(max_length = 100, choices = SESSION_CHOICES)
    attendee = models.OneToOneField(Attendee, on_delete=models.CASCADE, related_name="session")


class Food(models.Model):

    FOOD_CHOICES =[
        ('BLT Sandwich', 'BLT Sandwich'),
        ('Pizza', 'Pizza'),
        ('Tomato Soup', 'Tomato Soup'),
        ('Pancakes', 'Pancakes'),
        ('Garden Salad', 'Garden Salad'),   
    ]

    RESTRICTIONS = [
        ('None', 'None'),
        ('Gluten-Free', 'Gluten-Free'),
        ('Nut-Free', 'Nut-Free'),
        ('Dairy-Free', 'Dairy-Free'),
        ('Vegetarian', 'Vegetarian'),
    ]

    preferences = models.CharField(max_length = 200, choices = FOOD_CHOICES)
    restrictions = models.CharField(max_length = 200, choices=RESTRICTIONS)
    attendee = models.OneToOneField(Attendee, on_delete=models.CASCADE, related_name="food")

