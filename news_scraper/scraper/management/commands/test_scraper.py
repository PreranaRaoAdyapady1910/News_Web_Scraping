from django.core.management.base import BaseCommand
from scraper.scraper_utils import TimesOfIndiaScraper
import requests
from bs4 import BeautifulSoup


class Command(BaseCommand):
    help = 'Test and debug the scraper'

    def handle(self, *args, **options):
        self.stdout.write('Testing scraper...')
        
        scraper = TimesOfIndiaScraper()
        
        try:
            response = requests.get(scraper.base_url, headers=scraper.headers, timeout=15)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Print some basic info about the page
            self.stdout.write(f'Page title: {soup.title.string if soup.title else "No title"}')
            self.stdout.write(f'Total links found: {len(soup.find_all("a"))}')
            
            # Try to find any links that might be news articles
            all_links = soup.find_all('a', href=True)
            news_patterns = ['/articleshow/', '/city/', '/sports/', '/business/', '/entertainment/', '/india/', '/world/']
            
            found_links = []
            for link in all_links[:100]:  # Check first 100 links
                href = link.get('href', '')
                if any(pattern in href for pattern in news_patterns):
                    title = link.get_text(strip=True)
                    if title and len(title) > 5:
                        found_links.append((title[:50], href))
            
            self.stdout.write(f'Found {len(found_links)} potential news links:')
            for title, href in found_links[:10]:  # Show first 10
                self.stdout.write(f'  - {title}: {href[:50]}...')
                
        except Exception as e:
            self.stdout.write(f'Error: {e}')