from django.shortcuts import render, get_object_or_404, reverse
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.views import generic
from .models import Book, Comment, Rating
from .forms import CommentForm, RatingForm, SubmitBookForm

# Create your views here.

class BookList(generic.ListView):
    
    queryset = Book.objects.all().filter(approved=1)
    template_name = "books/books_list.html"
    paginate_by = 10
    
    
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
    
    ``book``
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
            comment.user = request.user
            comment.book = book
            comment.save()
            messages.add_message(
                request, messages.SUCCESS,
                'Comment submitted and awaiting approval'
            )
            # Redirects user to current page to avoid repetitive submissions
            return HttpResponseRedirect(reverse('book_details', args=[slug]))
            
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
    
    
def book_submission(request):
    """
    Allows for submission of individual book :model: books.Book
    
    **Context**
    
    ``book``
        An instance of of :model: books.Book
        
    **Template**
    
    :Template:`books/submit_book.html`:
    """
    
    if request.method == "POST":
        book_form = SubmitBookForm(data=request.POST)
        if book_form.is_valid():
            book = book_form.save(commit=False)
            book.added_by = request.user
            book.save()
            messages.add_message(request, messages.SUCCESS, "Book has been submitted, and is now awaiting approval")
            # Redirects user to current page to avoid repetitive submissions
            return HttpResponseRedirect(reverse('submit'))
            
    
    book_submit_form = SubmitBookForm()
    
    return render(
        request,
        "books/submit_book.html",
        {
            "book_submit_form": book_submit_form,
        }
    )
    
def comment_edit(request, slug, comment_id):
    """
    View to edit comments.
    Submitted edited comments turns approved = False
    """
    if request.method == "POST":

        queryset = Book.objects.filter(approved=1)
        book = get_object_or_404(queryset, slug=slug)
        comment = get_object_or_404(Comment, pk=comment_id)
        comment_form = CommentForm(data=request.POST, instance=comment)

        if comment_form.is_valid() and comment.user == request.user:
            comment = comment_form.save(commit=False)
            comment.book = book
            comment.approved = False
            comment.save()
            messages.add_message(request, messages.SUCCESS, 'Comment Updated!')
        else:
            messages.add_message(request, messages.ERROR, 'Error updating comment!')

    return HttpResponseRedirect(reverse('book_details', args=[slug]))