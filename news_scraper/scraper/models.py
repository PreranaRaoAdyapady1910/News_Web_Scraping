from django.db import models
from django.utils import timezone


class Article(models.Model):
    title = models.CharField(max_length=500)
    url = models.URLField(unique=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    published_date = models.DateTimeField(null=True, blank=True)
    scraped_date = models.DateTimeField(default=timezone.now)
    category = models.CharField(max_length=100, blank=True)
    author = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-published_date', '-scraped_date']
    
    def __str__(self):
        return self.title[:100]
