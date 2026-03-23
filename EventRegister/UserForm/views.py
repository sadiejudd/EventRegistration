from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from .forms import AttendeeForm, FoodForm, SessionForm
from .models import Attendee, Session, Food

# Create your views here.

def attendeeView(request):
    if request.method == 'POST':
        form = AttendeeForm(request.POST)

        if form.is_valid():
            attendee = form.save()
            return redirect('session', id = attendee.id)

    else:
        form = AttendeeForm()
    
    return render(request, "UserForm/attendee.html", {"form": form})



def sessionView(request, id):
    attendee = get_object_or_404(Attendee, id = id)
   
    if request.method == 'POST':
        form = SessionForm(request.POST)

        if form.is_valid():
            session = form.save(commit=False)
            session.attendee = attendee
            form.save()
            return redirect('food', id = attendee.id)
    else:
        form = SessionForm()

    return render(request, "UserForm/session.html", {"form": form})


def foodView(request, id):
    attendee = get_object_or_404(Attendee, id = id)

    if request.method == 'POST':
        form = FoodForm(request.POST)

        if form.is_valid():
            food = form.save(commit=False)
            food.attendee = attendee
            food.save()
            return redirect("thankYou")

    else:
        form = FoodForm()

    return render(request, "UserForm/food.html", {"form": form})


def thankYou(request):
    return render(request, "UserForm/thankyou.html")


def participants(request):
    people = Attendee.objects.all()
    return render(request, "UserForm/people.html", {"people": people})

def editAttendee(request, id):
    attendee = get_object_or_404(Attendee, id = id)

    if request.method == 'POST':
        form = AttendeeForm(request.POST, instance=attendee)

        if form.is_valid():
            form.save()
            return redirect('edit_session', id = attendee.id)
    else:
        form = AttendeeForm(instance=attendee)

    return render(request, "UserForm/attendee.html", {"form": form})

def editSession(request, id):
    attendee = get_object_or_404(Attendee, id = id)
    session = attendee.session

    if request.method == 'POST':
        form = SessionForm(request.POST, instance = session)

        if form.is_valid():
            session = form.save(commit = False)
            session.attendee = attendee
            session.save()
            return redirect('edit_food', id =attendee.id)
        
    else:
        form = SessionForm(instance = session)
        
    return render(request, "UserForm/session.html", {"form": form})

def editFood(request, id):
    attendee = get_object_or_404(Attendee, id = id)
    food = attendee.food

    if request.method == 'POST':
        
        form = FoodForm(request.POST, instance = food)

        if form.is_valid():
            food = form.save(commit= False)
            food.attendee = attendee
            food.save()
            return redirect('thankYou')
    else:
        form = FoodForm(instance=food)
        
    return render(request, "UserForm/food.html", {"form": form})


def deleteAttendee(request, id):
    attendee = get_object_or_404(Attendee, id=id)
    if request.method == 'POST':
        attendee.delete()
        return redirect('thankYou')
    
    return render(request, "UserForm/confirm.html", {"attendee": attendee})


