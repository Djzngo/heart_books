from . import views
from django.urls import path

urlpatterns = [
    path('', views.book_of_the_day, name='home'),
    path('Library/', views.BookList.as_view(), name='library'),
]