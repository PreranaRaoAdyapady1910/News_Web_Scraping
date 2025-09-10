from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Article
from .simple_scraper import scrape_times_of_india


def home(request):
    articles = Article.objects.all()[:10]  # Show only 10 articles max
    
    context = {
        'articles': articles,
        'total_articles': articles.count()
    }
    return render(request, 'scraper/home.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def scrape_news(request):
    try:
        saved_count = scrape_times_of_india()
        
        return JsonResponse({
            'status': 'success',
            'message': f'Successfully scraped and saved {saved_count} new articles',
            'saved_count': saved_count
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error', 
            'message': f'Error occurred while scraping: {str(e)}'
        })


def article_detail(request, article_id):
    try:
        article = Article.objects.get(id=article_id)
        return render(request, 'scraper/article_detail.html', {'article': article})
    except Article.DoesNotExist:
        return render(request, 'scraper/404.html', status=404)
