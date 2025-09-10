from django.core.management.base import BaseCommand
from scraper.scraper_utils import TimesOfIndiaScraper


class Command(BaseCommand):
    help = 'Scrape news articles from Times of India'

    def handle(self, *args, **options):
        self.stdout.write('Starting news scraping...')
        
        scraper = TimesOfIndiaScraper()
        saved_count = scraper.save_articles()
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully scraped {saved_count} articles')
        )