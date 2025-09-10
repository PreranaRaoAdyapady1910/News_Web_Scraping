from django.core.management.base import BaseCommand
import requests
from bs4 import BeautifulSoup


class Command(BaseCommand):
    def handle(self, *args, **options):
        url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        print(f"Status: {response.status_code}")
        
        # Try different parsers
        parsers = ['xml', 'html.parser', 'lxml']
        
        for parser in parsers:
            try:
                soup = BeautifulSoup(response.content, parser)
                items = soup.find_all('item')
                print(f"Parser '{parser}': Found {len(items)} items")
                
                if items:
                    first_item = items[0]
                    title = first_item.find('title')
                    link = first_item.find('link')
                    print(f"  First item title: {title.get_text() if title else 'None'}")
                    print(f"  First item link: {link.get_text() if link else 'None'}")
                    break
            except Exception as e:
                print(f"Parser '{parser}' failed: {e}")