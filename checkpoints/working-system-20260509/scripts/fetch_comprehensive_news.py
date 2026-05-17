#!/usr/bin/env python3
"""
Comprehensive news fetcher for all categories (politics, geopolitics, economics, technology, science, sports, entertainment)
"""

import requests
import json
import yaml
from datetime import datetime, timedelta
from pathlib import Path
import time

def load_config():
    """Load configuration from config.yaml"""
    config_path = Path(__file__).parent.parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def fetch_articles(query, api_key, max_results=5, days_back=1):
    """Fetch articles from NewsAPI with rate limiting"""
    try:
        url = "https://newsapi.org/v2/everything"

        # Calculate date range
        to_date = datetime.now()
        from_date = to_date - timedelta(days=days_back)

        params = {
            "q": query,
            "apiKey": api_key,
            "pageSize": min(max_results, 20),  # NewsAPI max is 20 for free tier
            "sortBy": "publishedAt",
            "language": "en",
            "from": from_date.strftime("%Y-%m-%d"),
            "to": to_date.strftime("%Y-%m-%d")
        }

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        articles = response.json().get("articles", [])

        # Add small delay to respect API rate limits
        time.sleep(0.2)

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

    print(f"✅ Saved {len(articles)} {category} articles to {filename}")
    return articles

def remove_duplicates(articles):
    """Remove duplicate articles based on URL"""
    seen = set()
    unique_articles = []
    for article in articles:
        url = article.get("url", "")
        title = article.get("title", "").lower()

        # Create unique identifier from URL and title
        identifier = f"{url}|{title}"

        if identifier not in seen and url and title:
            unique_articles.append(article)
            seen.add(identifier)

    return unique_articles

def filter_quality_articles(articles):
    """Filter out low-quality articles"""
    quality_articles = []

    for article in articles:
        # Skip articles with incomplete data
        if not article.get("title") or not article.get("description"):
            continue

        # Skip articles that are too short
        if len(article.get("description", "")) < 50:
            continue

        # Skip articles with generic titles
        title_lower = article.get("title", "").lower()
        if any(skip_word in title_lower for skip_word in ["removed", "deleted", "[removed]"]):
            continue

        quality_articles.append(article)

    return quality_articles

def main():
    """Main function to fetch comprehensive news"""
    config = load_config()
    api_key = config["news_sources"]["newsapi"]["api_key"]

    if not api_key or api_key == "YOUR_NEWSAPI_KEY":
        print("⚠️  ERROR: Please set your NewsAPI key in config.yaml")
        print("Get a free key at: https://newsapi.org")
        return

    # Get output settings
    output_config = config.get("output", {})
    articles_per_category = output_config.get("articles_per_category", 8)
    category_weights = output_config.get("category_weights", {})

    all_articles = {}
    total_fetched = 0

    # Date range
    to_date = datetime.now()
    from_date = to_date - timedelta(days=2)  # 2 days back for more content
    print(f"\n📅 Fetching articles from: {from_date.strftime('%Y-%m-%d')} to {to_date.strftime('%Y-%m-%d')}")
    print(f"🎯 Target: {articles_per_category} articles per category\n")

    # Process each category
    categories = config.get("search_keywords", {})

    for category, keywords in categories.items():
        print(f"\n📰 Fetching {category.upper()} news...")

        category_articles = []
        weight = category_weights.get(category, 5)
        max_per_keyword = max(2, articles_per_category // len(keywords) + 1)

        for i, keyword in enumerate(keywords):
            print(f"  🔍 Searching: '{keyword}' ({i+1}/{len(keywords)})")

            articles = fetch_articles(
                keyword,
                api_key,
                max_results=max_per_keyword,
                days_back=2
            )

            if articles:
                category_articles.extend(articles)
                print(f"    Found {len(articles)} articles")
            else:
                print(f"    No articles found")

        # Process category articles
        if category_articles:
            # Remove duplicates
            unique_articles = remove_duplicates(category_articles)
            print(f"  📝 {len(unique_articles)} unique articles after deduplication")

            # Filter for quality
            quality_articles = filter_quality_articles(unique_articles)
            print(f"  ✨ {len(quality_articles)} high-quality articles")

            # Apply category weight and limit
            target_count = min(len(quality_articles), articles_per_category)
            if weight > 5:  # Higher priority categories get more articles
                target_count = min(len(quality_articles), articles_per_category + 2)

            final_articles = quality_articles[:target_count]

            if final_articles:
                save_raw_articles(final_articles, category)
                all_articles[category] = final_articles
                total_fetched += len(final_articles)
                print(f"  ✅ Saved {len(final_articles)} {category} articles")

        else:
            print(f"  ❌ No articles found for {category}")

    # Summary
    print(f"\n🎉 COMPREHENSIVE NEWS FETCH COMPLETE!")
    print(f"📊 Total articles fetched: {total_fetched}")

    for category, articles in all_articles.items():
        print(f"   • {category.capitalize()}: {len(articles)} articles")

    print(f"\n📁 All articles saved to: data/raw/")
    print(f"🔄 Next step: Run translation and comprehensive summary scripts")
    print(f"🌐 Then update web interface with: node web/scripts/data-bridge.js")

    return all_articles

if __name__ == "__main__":
    main()