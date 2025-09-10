import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_scraper.settings')
django.setup()

from scraper.scraper_utils import TimesOfIndiaScraper

scraper = TimesOfIndiaScraper()
articles = scraper.get_articles_from_rss()
print(f"Found {len(articles)} articles")

for i, article in enumerate(articles[:3]):
    print(f"{i+1}. {article['title']}")
    print(f"   URL: {article['url']}")
    print()