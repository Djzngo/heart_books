from django.shortcuts import render
from django.views import generic
from .models import Book, Comment, Rating

# Create your views here.

class BookList(generic.ListView):
    
    queryset = Book.objects.all()
    template_name = "books/books_list.html"
    paginate_by = 10
    
    
def book_of_the_day(request):
    
    book = Book.objects.order_by('-id').first()
    
    return render(
        request,
        "books/index.html",
        {
            "book": book,
        }
    )