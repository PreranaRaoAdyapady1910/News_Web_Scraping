from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'published_date', 'scraped_date')
    list_filter = ('category', 'published_date', 'scraped_date')
    search_fields = ('title', 'content', 'author')
    readonly_fields = ('scraped_date',)
    ordering = ('-scraped_date',)
