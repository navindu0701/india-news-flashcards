# Customization Guide

Customize the news aggregator to fit your needs!

## 📰 Add More News Sources

Currently supports **NewsAPI**. To add more sources:

### Add RSS Feeds
Edit `config.yaml`:
```yaml
news_sources:
  rss_feeds:
    - "https://feeds.bbci.co.uk/news/rss.xml"
    - "https://feeds.reuters.com/reuters/businessNews"
```

Then update `scripts/fetch_news.py` to support RSS:
```python
import feedparser
for feed_url in config["news_sources"]["rss_feeds"]:
    feed = feedparser.parse(feed_url)
    articles.extend(feed.entries)
```

### Add Other APIs
- **Guardian API**: https://open-platform.theguardian.com/
- **New York Times API**: https://developer.nytimes.com/
- **MediaStack API**: https://mediastack.com/

## 🔍 Change Search Keywords

Edit `config.yaml` to add/remove keywords:

```yaml
search_keywords:
  geopolitics:
    - "your custom keyword"
    - "another keyword"

  economics:
    - "specific economic topic"
```

## 🌐 Change Target Language

To translate to a different language instead of Hindi:

1. Edit `config.yaml`:
```yaml
languages:
  target: "es"  # Spanish
  # or "fr" for French, "de" for German, etc.
```

2. Update `scripts/translate.py` to use the new language code

## ✂️ Adjust Simplification Level

Edit `scripts/simplify.py`, change `max_sentences`:

```python
def simplify_text(text, max_sentences=3):  # Change 3 to 2 for shorter, 4 for longer
    ...
```

## 📄 Customize Report Format

Edit `scripts/generate_report.py` to:
- Change markdown formatting
- Add new sections (trends, expert analysis)
- Modify the article template

```python
def create_article_section(article, index):
    # Modify this function to change report format
```

## 🎨 Add Categories

Add new news categories beyond geopolitics and economics:

1. Edit `config.yaml`:
```yaml
search_keywords:
  geopolitics: [...]
  economics: [...]
  technology:  # New category
    - "AI"
    - "blockchain"
    - "cybersecurity"
```

2. Update `scripts/fetch_news.py` to handle new categories

## 📧 Send Reports via Email

Add email functionality to `scripts/main.py`:

```python
import smtplib
from email.mime.text import MIMEText

def send_email_report(markdown_content, recipient_email):
    msg = MIMEText(markdown_content)
    msg['Subject'] = f"Daily News Report - {datetime.now().strftime('%Y-%m-%d')}"
    msg['From'] = "your-email@gmail.com"
    msg['To'] = recipient_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login("your-email@gmail.com", "your-password")
        server.send_message(msg)
```

## 📱 Send to Telegram

Create a Telegram bot to receive daily reports:

```python
import requests

def send_telegram_report(markdown_content, bot_token, chat_id):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    requests.post(url, json={
        "chat_id": chat_id,
        "text": markdown_content,
        "parse_mode": "Markdown"
    })
```

## 📊 Add Analytics

Track statistics in `scripts/generate_report.py`:

```python
def add_analytics(geopolitics, economics):
    report = {
        "date": datetime.now(),
        "total_articles": len(geopolitics) + len(economics),
        "sources": get_unique_sources(geopolitics + economics),
        "top_keywords": get_trending_keywords(geopolitics + economics),
    }
    return report
```

## 🔐 Use Environment Variables

Instead of storing API keys in `config.yaml`:

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("NEWSAPI_KEY")
```

Then create `.env`:
```
NEWSAPI_KEY=your_key_here
```

## 🌍 Multi-Language Support

Support multiple languages simultaneously:

```yaml
languages:
  - name: "hindi"
    code: "hi"
  - name: "spanish"
    code: "es"
  - name: "french"
    code: "fr"
```

## 📈 Filter by Date Range

Add date filtering in `scripts/fetch_news.py`:

```python
params = {
    "q": query,
    "from": "2026-03-25",  # Last 7 days
    "to": "2026-03-31",
    "sortBy": "publishedAt"
}
```

## 🏷️ Add Tags and Categories

Automatically tag articles:

```python
def tag_article(article):
    if "trade" in article['title'].lower():
        article['tags'].append("trade")
    if "inflation" in article['title'].lower():
        article['tags'].append("inflation")
    return article
```

## 🔗 Integration with External Tools

### Save to Notion
```python
import requests

def save_to_notion(article, database_id):
    url = f"https://api.notion.com/v1/pages"
    requests.post(url, json={
        "parent": {"database_id": database_id},
        "properties": {
            "Title": {"title": [{"text": {"content": article['title']}}]},
            # ... more properties
        }
    })
```

### Save to MongoDB
```python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["news_db"]
collection = db["articles"]
collection.insert_many(articles)
```

## 🧪 Testing

Add tests for your customizations:

```python
# tests/test_translate.py
def test_translate_to_hindi():
    text = "Hello world"
    result = translate_text(text, "hi")
    assert result != text
    assert len(result) > 0
```

---

Need more customization examples? Check individual script files for inline documentation!
