from django import forms
import datetime
from .models import Comment, Rating, Book

class CommentForm(forms.ModelForm):
    """
    Form class for user to comment on books available in library.
    """
    
    class Meta:
        model = Comment
        fields = ('body',)

class RatingForm(forms.ModelForm):
    """
    Form class for user to submit their rating of a book available in library.
    """
    
    class Meta:
        model = Rating
        fields = ('rating',)
        
        
class SubmitBookForm(forms.ModelForm):
    """
    Form class for user to submit books to library for approval.
    """
    
    class Meta:
        model = Book
        fields = ('title', 'author',)