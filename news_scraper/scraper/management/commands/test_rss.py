from django.core.management.base import BaseCommand
import requests
from bs4 import BeautifulSoup


class Command(BaseCommand):
    help = 'Test RSS feeds'

    def handle(self, *args, **options):
        rss_urls = [
            "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
            "https://feeds.feedburner.com/timesofindia/rssfeedstopstories",
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
        for rss_url in rss_urls:
            try:
                self.stdout.write(f'\nTesting RSS feed: {rss_url}')
                response = requests.get(rss_url, headers=headers, timeout=15)
                self.stdout.write(f'Status: {response.status_code}')
                self.stdout.write(f'Content length: {len(response.content)}')
                self.stdout.write(f'Content type: {response.headers.get("content-type", "unknown")}')
                
                # Save first 1000 chars to see what we got
                content_preview = response.text[:1000]
                self.stdout.write(f'Content preview:\n{content_preview}')
                
                # Try parsing as XML
                soup = BeautifulSoup(response.content, 'xml')
                items = soup.find_all('item')
                self.stdout.write(f'XML items found: {len(items)}')
                
                # Try parsing as HTML if XML fails
                if len(items) == 0:
                    soup_html = BeautifulSoup(response.content, 'html.parser')
                    items_html = soup_html.find_all('item')
                    self.stdout.write(f'HTML items found: {len(items_html)}')
                
            except Exception as e:
                self.stdout.write(f'Error with {rss_url}: {e}')