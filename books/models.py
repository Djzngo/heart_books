from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField

# Create your models here.

class Book(models.Model):
    
    custom_author = "Deleted User"
    
    title = models.CharField(max_length=50, unique=False)
    slug = models.SlugField(max_length=50, unique=True, default="", blank=False)
    author = models.CharField(max_length=50, unique=False)
    image = CloudinaryField('image', default="placeholder")
    published = models.DateField(blank=True)
    approved = models.BooleanField(default=False)
    added_on = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ["-added_on"]
        
    def __str__(self):
        return f"Book: {self.title} | Author: {self.author} | Published: {self.published}"
    

class Comment(models.Model):
    
    book = models.ForeignKey(
        Book, on_delete=models.CASCADE, related_name="comments"
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="commenter"
    )
    body = models.TextField(max_length=200, blank=False)
    approved = models.BooleanField(default=False)
    created_on = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created_on"]
    
    def __str__(self):
         return f"{self.book}"
    
    
class Rating(models.Model):
    
    
    # String choices which equal a value integer to calculate 'mean' rating
        class RATING(models.IntegerChoices):
            WASTEOFTIME = 1
            NOTGREAT = 2
            MID = 3
            PRETTYGOOD = 4
            UNREAL = 5
            
        rating = models.IntegerField(choices=RATING, default=1)
        book = models.ForeignKey(
                Book, on_delete=models.CASCADE, related_name="rated"
            )
        user = models.ForeignKey(
            User, on_delete=models.CASCADE, related_name="rater"
        )
        rated_on = models.DateTimeField(auto_now_add=True)
        
        class Meta:
                ordering = ["-rated_on"]
        
        def __str__(self):
             return f"Book: {self.book} | Username: {self.user} | Rating: {self.rating}"