#!/usr/bin/env python3
"""
Translate articles to Hindi using deep-translator
"""

import json
import yaml
from pathlib import Path
from datetime import datetime

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False

def load_config():
    """Load configuration"""
    config_path = Path(__file__).parent.parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def translate_text(text, target_language="hi"):
    """Translate using deep_translator (free, no API key needed)"""
    if not text or len(text.strip()) == 0:
        return text

    try:
        translator = GoogleTranslator(source='en', target=target_language)
        # Split long text into chunks (Google Translate has limits)
        max_chars = 4500
        if len(text) > max_chars:
            chunks = [text[i:i+max_chars] for i in range(0, len(text), max_chars)]
            translated_chunks = [translator.translate(chunk) for chunk in chunks]
            return ''.join(translated_chunks)
        else:
            return translator.translate(text)
    except Exception as e:
        return text  # Return original text if translation fails

def translate_article(article):
    """Translate article fields to Hindi"""
    if not TRANSLATOR_AVAILABLE:
        return article

    translated_article = article.copy()

    # Translate title
    if 'title' in article and article['title']:
        translated_title = translate_text(article['title'])
        translated_article['title_hi'] = translated_title

    # Translate description
    if 'description' in article and article['description']:
        translated_desc = translate_text(article['description'])
        translated_article['description_hi'] = translated_desc

    # Translate content
    if 'content' in article and article['content']:
        translated_content = translate_text(article['content'])
        translated_article['content_hi'] = translated_content

    return translated_article

def load_raw_articles(category):
    """Load the latest raw articles"""
    data_dir = Path(__file__).parent.parent / "data" / "raw"
    files = sorted(data_dir.glob(f"{category}_*.json"), reverse=True)

    if not files:
        print(f"No raw articles found for {category}")
        return []

    latest_file = files[0]
    with open(latest_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_translated_articles(articles, category):
    """Save translated articles"""
    data_dir = Path(__file__).parent.parent / "data" / "translated"
    data_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = data_dir / f"{category}_{timestamp}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {len(articles)} translated articles to {filename}")
    return filename

def main():
    """Translate articles"""
    if not TRANSLATOR_AVAILABLE:
        print("❌ Translation library not available. Install: pip install deep-translator")
        return

    config = load_config()

    for category in ["geopolitics", "economics"]:
        print(f"\n🌐 Translating {category} articles to Hindi...")

        articles = load_raw_articles(category)
        if not articles:
            print(f"   No articles found for {category}")
            continue

        translated_articles = []
        for i, article in enumerate(articles, 1):
            title = article.get('title', '')[:50]
            print(f"  [{i}/{len(articles)}] {title}...")
            translated_article = translate_article(article)
            translated_articles.append(translated_article)

        save_translated_articles(translated_articles, category)

    print("\n✅ Translation complete!")

if __name__ == "__main__":
    main()
