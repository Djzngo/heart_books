from django.shortcuts import render, get_object_or_404
from django.views import generic
from .models import Book, Comment, Rating

# Create your views here.

class BookList(generic.ListView):
    
    queryset = Book.objects.all()
    template_name = "books/books_list.html"
    paginate_by = 8
    
    
def book_of_the_day(request):
    """
    Display latest book approved :model: `books.Book`
    
    **Template**
    
    :template:`books/index.html`:
    """
    
    book = Book.objects.order_by('-id').filter(approved=1).first()
    
    return render(
        request,
        "books/index.html",
        {
            "book": book,
        }
    )