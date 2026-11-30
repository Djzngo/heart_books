from django.shortcuts import render, get_object_or_404, reverse
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.views import generic
from .models import Book, Comment, Rating
from .forms import CommentForm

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
    

def book_details(request, slug):
    """
    Displays details of the books including comments, and ratings :model: `books.Book`
    
    **Context**
    
    ``post``
        An instance of :model: `books.Book`.
    ``comments``
    ``ratings``
    
    **Template**
    
    :template:`books/book_details.html`
    """
    
    queryset = Book.objects.filter(approved=1)
    book = get_object_or_404(queryset, slug=slug)
    comments = book.comments.all().order_by("created_on")
    comment_count = book.comments.filter(approved=True).count()
    
    #Rating counter
    rating_total_count = Rating.objects.filter(book=book).count()
    rating_wot_count = Rating.objects.filter(rating=1, book=book).count()
    rating_ng_count = Rating.objects.filter(rating=2, book=book).count()
    rating_mid_count = Rating.objects.filter(rating=3, book=book).count()
    rating_pg_count = Rating.objects.filter(rating=4, book=book).count()
    rating_ur_count = Rating.objects.filter(rating=5, book=book).count()
    rating_average = rating_total_count / 5
    
    if request.method == "POST":
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            messages.add_message(
                request, messages.SUCCESS,
                'Comment submitted and awaiting approval'
            )
            
    comment_form = CommentForm()
    
    return render(
        request,
        "books/book_details.html",
        {
            "book": book,
            "comments": comments,
            "comment_count": comment_count,
            "comment_form": comment_form,
            "rating_total_count": rating_total_count,
            "rating_wot_count": rating_wot_count,
            "rating_ng_count": rating_ng_count,
            "rating_mid_count": rating_mid_count,
            "rating_pg_count": rating_pg_count,
            "rating_ur_count": rating_ur_count,
            "rating_average": rating_average,
        },
    )
    