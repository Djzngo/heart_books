from django.shortcuts import render, get_object_or_404, reverse
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.views import generic
from django.db.models import Q
from django.contrib.postgres.search import SearchVector, SearchQuery
from .models import Book, Comment, Rating
from .forms import CommentForm, RatingForm, SubmitBookForm

# Create your views here.

class BookList(generic.ListView):
    
    queryset = Book.objects.all().filter(approved=1)
    template_name = "books/books_list.html"
    paginate_by = 10
    

def search_result(request):
    
    query = request.GET.get('q')
    # book = Book.objects.annotate(
    #     search=SearchVector('title', 'author')
    #     ).filter(
    #         search=SearchQuery(query)
    #     )
    
    book = Book.objects.filter(
        Q(title__icontains=query) | Q(author__icontains=query)
    )
    
    return render(
        request,
        "books/search_result.html",
        {
            "query": book,
            "search": query,
        }
    )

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
    comments = book.comments.all().order_by("-updated_on")
    comment_count = book.comments.filter(approved=True).count()
    
    #Rating counter
    ratings = Rating.objects.filter(book=book.id)
    total_raters = Rating.objects.filter(book=book.id).count()
    rating_one_count = Rating.objects.filter(rating=1, book=book).count()
    rating_two_count = Rating.objects.filter(rating=2, book=book).count()
    rating_three_count = Rating.objects.filter(rating=3, book=book).count()
    rating_four_count = Rating.objects.filter(rating=4, book=book).count()
    rating_five_count = Rating.objects.filter(rating=5, book=book).count()
    total_rating = (rating_one_count * 1) + (rating_two_count * 2) + (rating_three_count * 3) + (rating_four_count * 4) + (rating_five_count * 5)
    if total_rating == 0:
        average_rating = None
    else:
        average_rating = round(total_rating / total_raters, 2)
    
    
    # Comment form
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
    
    # Rating form
    if request.method == "POST":
        rating_form = RatingForm(data=request.POST)
        if rating_form.is_valid():
            rating = rating_form.save(commit=False)
            rating.user = request.user
            rating.book = book
            rating.save()
            messages.add_message(
                request, messages.SUCCESS,
                'Rating submitted.'
            )
            # Redirects user to current page to avoid repetitive submissions
            return HttpResponseRedirect(reverse('book_details', args=[slug]))
        
    rating_form = RatingForm()
    
    return render(
        request,
        "books/book_details.html",
        {
            "book": book,
            "comments": comments,
            "comment_count": comment_count,
            "comment_form": comment_form,
            "ratings": ratings,
            "rating_form": rating_form,
            "rating_one_count": rating_one_count,
            "rating_two_count": rating_two_count,
            "rating_three_count": rating_three_count,
            "rating_four_count": rating_four_count,
            "rating_five_count": rating_five_count,
            "total_raters": total_raters,
            "average_rating": average_rating,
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
            messages.add_message(request, messages.SUCCESS, 'Comment: ' + str(comment_id) + ' has been updated.')
        else:
            messages.add_message(request, messages.ERROR, 'Error updating comment!')

    return HttpResponseRedirect(reverse('book_details', args=[slug]))


def comment_delete(request, slug, comment_id):
    """
    view to delete comment
    """
    queryset = Book.objects.filter(approved=1)
    book = get_object_or_404(queryset, slug=slug)
    comment = get_object_or_404(Comment, pk=comment_id)

    if comment.user == request.user:
        comment.book = book
        comment.delete()
        messages.add_message(request, messages.SUCCESS, 'Selected comment: ' + str(comment_id) + ' has been deleted.')
    else:
        messages.add_message(request, messages.ERROR, 'You can only delete your own comments.')

    return HttpResponseRedirect(reverse('book_details', args=[slug]))


def rating_edit(request, slug, rating_id):
    """
    View to edit submitted rating
    Prevents user from submitting multiple ratings on one book.
    """
    
    if request.method == "POST":
        
        queryset = Book.objects.filter(approved=1)
        book = get_object_or_404(queryset, slug=slug)
        rating = get_object_or_404(Rating, pk=rating_id)
        rating_form = RatingForm(data=request.POST, instance=rating)
        
        if rating_form.is_valid() and rating.user == request.user:
            rating = rating_form.save(commit=False)
            rating.book = book
            rating.save()
            messages.add_message(request, messages.SUCCESS, 'Rating updated!')
        else:
            messages.add_message(request, messages.ERROR, 'Error updating rating!')
            
    return HttpResponseRedirect(reverse('book_details', args=[slug]))