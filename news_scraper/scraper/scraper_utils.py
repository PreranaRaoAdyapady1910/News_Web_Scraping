import requests
from bs4 import BeautifulSoup
from datetime import datetime
from django.utils import timezone
from .models import Article
import logging

logger = logging.getLogger(__name__)


class TimesOfIndiaScraper:
    def __init__(self):
        self.base_url = "https://timesofindia.indiatimes.com/"
        self.rss_urls = [
            "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
        ]
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def get_articles_from_rss(self):
        articles_data = []
        
        for rss_url in self.rss_urls:
            try:
                print(f"Fetching RSS feed: {rss_url}")
                response = requests.get(rss_url, headers=self.headers, timeout=15)
                response.raise_for_status()
                print(f"RSS Response status: {response.status_code}")
                
                # Debug: check content
                print(f"Content length: {len(response.content)}")
                print(f"Content type: {response.headers.get('content-type', 'unknown')}")
                
                # Try XML parser with lxml
                soup = BeautifulSoup(response.content, 'lxml-xml')
                items = soup.find_all('item')
                print(f"Found {len(items)} items with lxml-xml parser")
                
                # If no items found, try other parsers
                if not items:
                    soup = BeautifulSoup(response.content, 'xml')
                    items = soup.find_all('item')
                    print(f"Found {len(items)} items with xml parser")
                
                if not items:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    items = soup.find_all('item')
                    print(f"Found {len(items)} items with html parser")
                
                for item in items:
                    title = item.find('title')
                    link = item.find('link')
                    description = item.find('description')
                    pub_date = item.find('pubDate')
                    
                    if title and link:
                        article_data = {
                            'title': title.get_text(strip=True),
                            'url': link.get_text(strip=True),
                            'summary': description.get_text(strip=True) if description else '',
                            'scraped_date': timezone.now()
                        }
                        
                        # Try to parse publication date
                        if pub_date:
                            try:
                                from datetime import datetime
                                pub_date_str = pub_date.get_text(strip=True)
                                # RSS dates are usually in RFC 2822 format
                                article_data['published_date'] = datetime.strptime(
                                    pub_date_str, '%a, %d %b %Y %H:%M:%S %z'
                                )
                            except:
                                pass  # If date parsing fails, just skip it
                        
                        articles_data.append(article_data)
                
            except Exception as e:
                print(f"Error fetching RSS feed {rss_url}: {e}")
                continue
        
        # Remove duplicates based on URL and limit results
        seen_urls = set()
        unique_articles = []
        for article in articles_data:
            if article['url'] not in seen_urls:
                seen_urls.add(article['url'])
                unique_articles.append(article)
                if len(unique_articles) >= 20:  # Limit to 20 articles
                    break
        
        print(f"Total unique articles found: {len(unique_articles)}")
        return unique_articles
    
    def scrape_article_content(self, url):
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            content_div = soup.find('div', {'class': '_s30J clearfix'}) or soup.find('div', {'class': 'Normal'})
            content = ""
            if content_div:
                paragraphs = content_div.find_all('p')
                content = ' '.join([p.get_text(strip=True) for p in paragraphs])
            
            return content[:1000] if content else ""
            
        except Exception as e:
            print(f"Error scraping article content from {url}: {e}")
            return ""
    
    def save_articles(self):
        print("Starting article scraping process...")
        articles_data = self.get_articles_from_rss()
        saved_count = 0
        
        print(f"Retrieved {len(articles_data)} articles from RSS feeds")
        
        for i, article_data in enumerate(articles_data, 1):
            print(f"Processing article {i}/{len(articles_data)}: {article_data['title'][:50]}...")
            
            try:
                defaults = {
                    'title': article_data['title'],
                    'scraped_date': article_data['scraped_date'],
                    'summary': article_data.get('summary', ''),
                }
                
                # Add published_date if available
                if 'published_date' in article_data:
                    defaults['published_date'] = article_data['published_date']
                
                article, created = Article.objects.get_or_create(
                    url=article_data['url'],
                    defaults=defaults
                )
                
                if created:
                    print(f"  New article created, fetching additional content...")
                    content = self.scrape_article_content(article_data['url'])
                    if content:
                        article.content = content
                    article.save()
                    saved_count += 1
                    print(f"  Saved successfully!")
                else:
                    print(f"  Article already exists, skipping...")
                    
            except Exception as e:
                print(f"  Error saving article: {e}")
                continue
        
        print(f"Scraping complete. Saved {saved_count} new articles.")
        return saved_count