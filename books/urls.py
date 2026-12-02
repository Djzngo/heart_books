from . import views
from django.urls import path

urlpatterns = [
    path('', views.book_of_the_day, name='home'),
    path('Library/', views.BookList.as_view(), name='library'),
    path('Submit/', views.book_submission, name='submit'),
    path('<slug:slug>/', views.book_details, name='book_details'),
]