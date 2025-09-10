from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('scrape/', views.scrape_news, name='scrape_news'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
]