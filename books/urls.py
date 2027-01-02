from . import views
from django.urls import path

urlpatterns = [
    path('', views.book_of_the_day, name='home'),
    path('Library/', views.BookList.as_view(), name='library'),
    path('Submit/', views.book_submission, name='submit'),
    path('Search/', views.search_result, name='search_result'),
    path('<slug:slug>/edit_comment/<int:comment_id>', views.comment_edit, name='comment_edit'),
    path('<slug:slug>/delete_comment/<int:comment_id>', views.comment_delete, name='comment_delete'),
    path('<slug:slug>/edit_rating/<int:rating_id>', views.rating_edit, name='rating_edit'),
    path('<slug:slug>/', views.book_details, name='book_details'),
]