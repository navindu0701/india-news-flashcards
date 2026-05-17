#!/usr/bin/env python3
"""
Simplify articles to short, easy-to-understand summaries
"""

import json
import yaml
from pathlib import Path
from datetime import datetime

def load_config():
    """Load configuration"""
    config_path = Path(__file__).parent.parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def simplify_text(text, max_sentences=3):
    """Create a simplified version of text"""
    if not text:
        return ""

    # Split into sentences (basic approach)
    sentences = text.split('. ')

    # Take first N sentences
    simplified = '. '.join(sentences[:max_sentences])
    if not simplified.endswith('.'):
        simplified += '.'

    return simplified

def simplify_article(article):
    """Create simplified version of article"""
    simplified = {
        "title": article.get("title", ""),
        "title_hi": article.get("title_hi", ""),
        "source": article.get("source", {}).get("name", "Unknown"),
        "url": article.get("url", ""),
        "image": article.get("urlToImage", ""),
        "published_at": article.get("publishedAt", ""),
    }

    # Simplified English summary
    description = article.get("description", "")
    if description:
        simplified["summary_en"] = simplify_text(description, max_sentences=2)
    else:
        simplified["summary_en"] = simplify_text(article.get("content", ""), max_sentences=2)

    # Simplified Hindi summary
    description_hi = article.get("description_hi", "")
    if description_hi:
        simplified["summary_hi"] = simplify_text(description_hi, max_sentences=2)
    elif "title_hi" in article:
        simplified["summary_hi"] = article.get("title_hi", "")

    return simplified

def load_translated_articles(category):
    """Load the latest translated articles"""
    data_dir = Path(__file__).parent.parent / "data" / "translated"
    files = sorted(data_dir.glob(f"{category}_*.json"), reverse=True)

    if not files:
        print(f"No translated articles found for {category}")
        return []

    latest_file = files[0]
    with open(latest_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_simplified_articles(articles, category):
    """Save simplified articles"""
    data_dir = Path(__file__).parent.parent / "data" / "simplified"
    data_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = data_dir / f"{category}_{timestamp}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(articles)} simplified articles to {filename}")
    return filename

def main():
    """Simplify articles"""
    print("\n✂️  Simplifying articles...")

    for category in ["geopolitics", "economics"]:
        print(f"\nSimplifying {category} articles...")

        articles = load_translated_articles(category)
        if not articles:
            continue

        simplified_articles = [simplify_article(article) for article in articles]
        save_simplified_articles(simplified_articles, category)

    print("\n✅ Simplification complete!")

if __name__ == "__main__":
    main()
