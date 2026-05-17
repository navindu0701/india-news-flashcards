#!/usr/bin/env python3
"""
Simple processor to create comprehensive summaries for all categories
"""

import json
import glob
from pathlib import Path
from datetime import datetime

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False

def extract_key_sentences(text, num_sentences=3):
    """Extract key sentences from text"""
    if not text:
        return ""

    # Split into sentences
    sentences = text.replace(".", ".|").replace("!", "!|").replace("?", "?|").split("|")
    sentences = [s.strip() for s in sentences if s.strip() and len(s.strip()) > 20]

    # Take first few sentences for summary
    return " ".join(sentences[:num_sentences])

def translate_text(text, target_lang="hi"):
    """Translate text to Hindi"""
    if not TRANSLATOR_AVAILABLE or not text:
        return None

    try:
        translator = GoogleTranslator(source='en', target=target_lang)
        # Split long text to avoid API limits
        if len(text) > 500:
            text = text[:500] + "..."
        return translator.translate(text)
    except Exception as e:
        print(f"    Translation error: {e}")
        return None

def process_category(raw_file_path):
    """Process a single category file"""

    filename = Path(raw_file_path).name
    category = filename.split('_')[0]

    print(f"\n📝 Processing {category.upper()} articles...")

    try:
        # Load raw articles
        with open(raw_file_path, 'r', encoding='utf-8') as f:
            articles = json.load(f)

        if not articles:
            print(f"  ⚠️  No articles found in {filename}")
            return False

        comprehensive_articles = []

        for i, article in enumerate(articles, 1):
            title = article.get("title", "")[:60] + ("..." if len(article.get("title", "")) > 60 else "")
            print(f"  [{i}/{len(articles)}] Processing: {title}")

            # Create comprehensive summary from description and content
            content = article.get("content", "") or ""
            description = article.get("description", "") or ""

            # Use content first, fall back to description
            source_text = content if content else description

            if source_text:
                comprehensive_summary_en = extract_key_sentences(source_text, 3)
            else:
                comprehensive_summary_en = description

            # Ensure we have some summary
            if not comprehensive_summary_en:
                comprehensive_summary_en = title

            # Translate to Hindi
            comprehensive_summary_hi = translate_text(comprehensive_summary_en)

            # Add comprehensive summaries to article
            article["comprehensive_summary_en"] = comprehensive_summary_en
            article["comprehensive_summary_hi"] = comprehensive_summary_hi

            comprehensive_articles.append(article)

        # Save comprehensive data
        comprehensive_dir = Path("data/comprehensive")
        comprehensive_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_file = comprehensive_dir / f"{category}_{timestamp}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(comprehensive_articles, f, indent=2, ensure_ascii=False)

        print(f"  ✅ Saved {len(comprehensive_articles)} articles to {output_file}")
        return True

    except Exception as e:
        print(f"  ❌ Error processing {category}: {e}")
        return False

def main():
    """Process all recent raw article files"""

    project_root = Path(__file__).parent.parent
    raw_data_dir = project_root / "data" / "raw"

    # Get all recent raw data files (from today's fetch)
    pattern = str(raw_data_dir / "*_2026-05-08_20-*.json")
    raw_files = glob.glob(pattern)

    if not raw_files:
        print("No recent raw data files found!")
        return

    print(f"Found {len(raw_files)} raw data files to process")

    # Process each category
    categories_processed = []

    for raw_file in raw_files:
        if process_category(raw_file):
            filename = Path(raw_file).name
            category = filename.split('_')[0]
            categories_processed.append(category)

    print(f"\n🎉 PROCESSING COMPLETE!")
    print(f"✅ Successfully processed {len(categories_processed)} categories:")
    for cat in categories_processed:
        print(f"   • {cat.capitalize()}")

    if categories_processed:
        print(f"\n🌐 Next: Update web interface with new data")
        print(f"Run: cd web && node scripts/data-bridge.js")

if __name__ == "__main__":
    main()