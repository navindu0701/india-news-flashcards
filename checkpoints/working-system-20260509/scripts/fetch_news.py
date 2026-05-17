#!/usr/bin/env python3
"""
Fetch news articles from NewsAPI for geopolitics and economics
"""

import requests
import json
import yaml
from datetime import datetime, timedelta
from pathlib import Path

def load_config():
    """Load configuration from config.yaml"""
    config_path = Path(__file__).parent.parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def fetch_articles(query, api_key, max_results=5, days_back=1):
    """Fetch articles from NewsAPI"""
    try:
        url = "https://newsapi.org/v2/everything"

        # Calculate date range
        to_date = datetime.now()
        from_date = to_date - timedelta(days=days_back)

        params = {
            "q": query,
            "apiKey": api_key,
            "pageSize": max_results,
            "sortBy": "publishedAt",
            "language": "en",
            "from": from_date.strftime("%Y-%m-%d"),
            "to": to_date.strftime("%Y-%m-%d")
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        articles = response.json().get("articles", [])
        return articles

    except requests.exceptions.RequestException as e:
        print(f"Error fetching articles for '{query}': {e}")
        return []

def save_raw_articles(articles, category):
    """Save raw articles to data/raw folder"""
    data_dir = Path(__file__).parent.parent / "data" / "raw"
    data_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = data_dir / f"{category}_{timestamp}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(articles)} articles to {filename}")
    return articles

def main():
    """Main function to fetch news"""
    config = load_config()
    api_key = config["news_sources"]["newsapi"]["api_key"]

    if api_key == "YOUR_NEWSAPI_KEY":
        print("⚠️  ERROR: Please set your NewsAPI key in config.yaml")
        print("Get a free key at: https://newsapi.org")
        return

    all_articles = {"geopolitics": [], "economics": []}

    # Date range for yesterday
    to_date = datetime.now()
    from_date = to_date - timedelta(days=1)
    print(f"\n📅 Fetching articles from: {from_date.strftime('%Y-%m-%d')} to {to_date.strftime('%Y-%m-%d')}")

    # Fetch geopolitics news (limit to 3-4 per keyword = 15-20 total for comprehensive coverage)
    # Using days_back=2 for free tier reliability (free tier has 24-hour delay)
    print("\n📰 Fetching geopolitics news (India-focused, comprehensive)...")
    for keyword in config["search_keywords"]["geopolitics"]:
        articles = fetch_articles(keyword, api_key, max_results=4, days_back=2)
        all_articles["geopolitics"].extend(articles)

    # Keep only unique articles
    seen = set()
    unique_geo = []
    for article in all_articles["geopolitics"]:
        url = article.get("url", "")
        if url not in seen:
            unique_geo.append(article)
            seen.add(url)
    # Get up to 15 geopolitics articles for comprehensive coverage
    all_articles["geopolitics"] = unique_geo[:15]

    if all_articles["geopolitics"]:
        save_raw_articles(all_articles["geopolitics"], "geopolitics")

    # Fetch economics news (limit to 2 per keyword = 10 total)
    print("\n💹 Fetching economics news (India-focused)...")
    for keyword in config["search_keywords"]["economics"]:
        articles = fetch_articles(keyword, api_key, max_results=2)
        all_articles["economics"].extend(articles)

    # Keep only unique articles
    seen = set()
    unique_econ = []
    for article in all_articles["economics"]:
        url = article.get("url", "")
        if url not in seen:
            unique_econ.append(article)
            seen.add(url)
    all_articles["economics"] = unique_econ[:5]  # Limit to 5

    if all_articles["economics"]:
        save_raw_articles(all_articles["economics"], "economics")

    print("\n✅ News fetching complete!")
    print(f"Total geopolitics articles: {len(all_articles['geopolitics'])}")
    print(f"Total economics articles: {len(all_articles['economics'])}")

if __name__ == "__main__":
    main()
