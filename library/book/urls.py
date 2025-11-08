from django.urls import path
from .views import *


urlpatterns=[
    path('home/',HomeView.as_view(),name="home"),
    path('addbook',AddBookview.as_view(),name="addbook"),
    path('bookdetails',BookDetailsView.as_view(),name="bookdetails"),
    path('deletebook/<int:id>',DeleteBookView.as_view(),name="deletebook"),
    path('editbook/<int:id>',EditBokkeView.as_view(),name="editbook")
]