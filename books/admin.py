from django.contrib import admin
from .models import Book, Comment, Rating


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display=("title", "author", "approved", "added_by", "slug")
    search_fields = ["title", "author",]
    list_filter = ("approved",)
    
    
# Register your models here.

admin.site.register(Comment)
admin.site.register(Rating)