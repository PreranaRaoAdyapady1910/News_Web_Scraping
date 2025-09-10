import requests
from bs4 import BeautifulSoup
from datetime import datetime
from django.utils import timezone
from .models import Article


def scrape_times_of_india():
    """Simple RSS-based scraper for Times of India"""
    url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        print(f"Fetching RSS feed: {url}")
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml-xml')
        items = soup.find_all('item')
        print(f"Found {len(items)} items in RSS feed")
        
        saved_count = 0
        
        for item in items[:10]:  # Limit to first 10 articles
            title_elem = item.find('title')
            link_elem = item.find('link')
            desc_elem = item.find('description')
            pub_date_elem = item.find('pubdate')
            
            if title_elem and link_elem:
                title = title_elem.get_text(strip=True)[:500]  # Limit title length
                url_link = link_elem.get_text(strip=True)
                description = desc_elem.get_text(strip=True) if desc_elem else ''
                
                try:
                    article, created = Article.objects.get_or_create(
                        url=url_link,
                        defaults={
                            'title': title,
                            'summary': description[:500],  # Limit summary length
                            'scraped_date': timezone.now()
                        }
                    )
                    
                    if created:
                        print(f"  Saved: {title[:50]}...")
                        saved_count += 1
                    
                except Exception as e:
                    print(f"  Error saving article: {e}")
                    continue
        
        # Keep only the latest 10 articles, delete older ones
        all_articles = Article.objects.all().order_by('-scraped_date')
        if all_articles.count() > 10:
            articles_to_delete = all_articles[10:]
            for article in articles_to_delete:
                article.delete()
            print(f"Deleted {len(articles_to_delete)} old articles to maintain max 10 articles")
        
        print(f"Successfully saved {saved_count} new articles")
        print(f"Total articles in database: {Article.objects.count()}")
        return saved_count
        
    except Exception as e:
        print(f"Error in scraping: {e}")
        return 0