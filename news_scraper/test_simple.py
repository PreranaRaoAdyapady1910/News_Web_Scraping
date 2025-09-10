import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_scraper.settings')
django.setup()

from scraper.simple_scraper import scrape_times_of_india

result = scrape_times_of_india()
print(f"Scraping completed with {result} articles saved")