import os
import django
import requests

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_scraper.settings')
django.setup()

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
response = requests.get(url, headers=headers, timeout=15)

print(f"Status: {response.status_code}")
print(f"Content length: {len(response.content)}")
print(f"Content type: {response.headers.get('content-type', 'unknown')}")

# Save content to file to inspect
with open('rss_content.xml', 'wb') as f:
    f.write(response.content)

print("Content saved to rss_content.xml")
print(f"First 500 chars:\n{response.text[:500]}")