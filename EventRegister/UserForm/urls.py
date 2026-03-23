from django.urls import path
from . import views

urlpatterns = [
    path("", views.attendeeView, name = "form"),
    path("session/<int:id>/", views.sessionView, name = "session"),
    path("food/<int:id>/", views.foodView, name = "food"),
    path("thankYou", views.thankYou, name = "thankYou"),
    path("people", views.participants, name = "list"),
    path('edit/<int:id>/', views.editAttendee, name = 'edit_attendee'),
    path('editSession/<int:id>/', views.editSession, name = 'edit_session'),
    path('editFood/<int:id>/', views.editFood, name = 'edit_food'),
    path("delete/<int:id>", views.deleteAttendee, name = "delete")
    
]