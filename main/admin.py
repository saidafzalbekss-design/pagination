from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Book


@admin.register(Book)
class BookAdmin(ModelAdmin):
    list_display = ['title', 'author', 'genre', 'price', 'year', 'has_pdf']
    list_filter = ['genre', 'year']
    search_fields = ['title', 'author']
    ordering = ['title']

    def has_pdf(self, obj):
        return bool(obj.pdf_file)
    has_pdf.boolean = True
    has_pdf.short_description = "PDF"
