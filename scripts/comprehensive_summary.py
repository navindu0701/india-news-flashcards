#!/usr/bin/env python3
"""
Create comprehensive 1-2 paragraph summaries from full article content
Focuses on capturing key facts and information for better reader experience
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

def extract_key_sentences(text, num_sentences=4):
    """Extract key sentences from text"""
    if not text:
        return ""

    # Split into sentences
    sentences = text.replace(".", ".|").replace("!", "!|").replace("?", "?|").split("|")
    sentences = [s.strip() for s in sentences if s.strip() and len(s.strip()) > 10]

    if not sentences:
        return text[:300]

    # Return first N sentences (usually contain key info)
    return " ".join(sentences[:num_sentences])

def create_comprehensive_summary(article):
    """Create 1-2 paragraph comprehensive summary from full article content"""
    title = article.get("title", "")
    description = article.get("description", "")
    content = article.get("content", "")

    # Build comprehensive text from all available content
    full_text = f"{title}. {description} {content}".strip()

    # Extract key information
    # Use description + beginning of content for best summary
    summary_parts = []

    # Add description if available (usually has key info)
    if description and len(description) > 50:
        summary_parts.append(description)

    # Add some content for more details
    if content and len(content) > 100:
        key_content = extract_key_sentences(content, num_sentences=3)
        summary_parts.append(key_content)

    if not summary_parts:
        summary_parts = [extract_key_sentences(full_text, num_sentences=5)]

    # Create 1-2 paragraph summary
    comprehensive_summary = " ".join(summary_parts)

    # Limit to reasonable length (2-3 paragraphs = ~400-600 words)
    if len(comprehensive_summary) > 600:
        # Split at sentence boundary near 600 chars
        sentences = comprehensive_summary.replace(".", ".|").split("|")
        result = ""
        for sent in sentences:
            if len(result) + len(sent) < 600:
                result += sent + "."
            else:
                break
        comprehensive_summary = result.strip()

    return comprehensive_summary

def translate_text(text, target_language="hi"):
    """Translate text to target language"""
    if not text or len(text.strip()) == 0:
        return text

    try:
        translator = GoogleTranslator(source='en', target=target_language)
        # Split long text into chunks
        max_chars = 4500
        if len(text) > max_chars:
            chunks = [text[i:i+max_chars] for i in range(0, len(text), max_chars)]
            translated_chunks = [translator.translate(chunk) for chunk in chunks]
            return ''.join(translated_chunks)
        else:
            return translator.translate(text)
    except Exception as e:
        return text

def process_article(article):
    """Process article and add comprehensive summaries"""
    processed = article.copy()

    # Create comprehensive English summary
    comprehensive_en = create_comprehensive_summary(article)
    processed['comprehensive_summary_en'] = comprehensive_en

    # Translate to Hindi
    if TRANSLATOR_AVAILABLE:
        comprehensive_hi = translate_text(comprehensive_en)
        processed['comprehensive_summary_hi'] = comprehensive_hi
    else:
        processed['comprehensive_summary_hi'] = comprehensive_en

    return processed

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

def save_comprehensive_articles(articles, category):
    """Save articles with comprehensive summaries"""
    data_dir = Path(__file__).parent.parent / "data" / "comprehensive"
    data_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = data_dir / f"{category}_{timestamp}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {len(articles)} articles with comprehensive summaries to {filename}")
    return filename

def main():
    """Create comprehensive summaries for geopolitics articles"""
    if not TRANSLATOR_AVAILABLE:
        print("⚠️  Translation library not available. Install: pip install deep-translator")
        return

    print("\n📝 Creating comprehensive summaries for geopolitics articles...\n")

    articles = load_raw_articles("geopolitics")
    if not articles:
        print("❌ No geopolitics articles found")
        return

    processed_articles = []
    for i, article in enumerate(articles, 1):
        title = article.get('title', '')[:70]
        print(f"  [{i}/{len(articles)}] Processing: {title}...")
        processed = process_article(article)
        processed_articles.append(processed)

    save_comprehensive_articles(processed_articles, "geopolitics")
    print(f"\n✅ Comprehensive summaries created for {len(processed_articles)} articles!")

if __name__ == "__main__":
    main()
