#!/usr/bin/env python3
"""
Process all raw articles from different categories into comprehensive summaries
"""

import json
import glob
from pathlib import Path
import subprocess
import sys
import os

def main():
    """Process all raw article categories"""

    # Get the project root directory
    project_root = Path(__file__).parent.parent
    raw_data_dir = project_root / "data" / "raw"

    # Get all recent raw data files (from today's fetch)
    pattern = str(raw_data_dir / "*_2026-05-08_20-*.json")
    raw_files = glob.glob(pattern)

    if not raw_files:
        print("No recent raw data files found!")
        return

    print(f"Found {len(raw_files)} raw data files to process:")
    for file_path in raw_files:
        filename = os.path.basename(file_path)
        category = filename.split('_')[0]
        print(f"  • {category.capitalize()}")

    # Process each category
    categories_processed = []

    for file_path in raw_files:
        filename = os.path.basename(file_path)
        category = filename.split('_')[0]

        print(f"\n📝 Processing {category.upper()} articles...")

        try:
            # Read the raw articles
            with open(file_path, 'r', encoding='utf-8') as f:
                articles = json.load(f)

            if not articles:
                print(f"  ⚠️  No articles found in {filename}")
                continue

            # Create comprehensive summaries using our existing script
            # We'll temporarily modify the file to process this category
            temp_comprehensive_script = create_temp_processing_script(category, articles)

            # Run the processing
            result = subprocess.run([
                sys.executable, temp_comprehensive_script
            ], capture_output=True, text=True, cwd=project_root)

            if result.returncode == 0:
                print(f"  ✅ Successfully processed {len(articles)} {category} articles")
                categories_processed.append(category)
            else:
                print(f"  ❌ Error processing {category}: {result.stderr}")

            # Clean up temp script
            if os.path.exists(temp_comprehensive_script):
                os.remove(temp_comprehensive_script)

        except Exception as e:
            print(f"  ❌ Error processing {category}: {e}")

    print(f"\n🎉 PROCESSING COMPLETE!")
    print(f"✅ Successfully processed {len(categories_processed)} categories:")
    for cat in categories_processed:
        print(f"   • {cat.capitalize()}")

    print(f"\n🔄 Next: Update web interface with new data")

def create_temp_processing_script(category, articles):
    """Create a temporary script to process specific category"""

    script_content = f'''#!/usr/bin/env python3
import json
import yaml
from pathlib import Path
from datetime import datetime

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False

def extract_key_sentences(text, num_sentences=4):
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
        print(f"    Translation error: {{e}}")
        return None

def main():
    # Article data for {category}
    articles = {json.dumps(articles, indent=2)}

    comprehensive_articles = []

    print(f"📝 Creating comprehensive summaries for {category} articles...")

    for i, article in enumerate(articles, 1):
        title = article.get("title", "")[:80] + ("..." if len(article.get("title", "")) > 80 else "")
        print(f"  [{{i}}/{{len(articles)}}] Processing: {{title}}")

        # Create comprehensive summary from description and content
        content = article.get("content", "") or article.get("description", "")

        if content:
            comprehensive_summary_en = extract_key_sentences(content, 3)
        else:
            comprehensive_summary_en = article.get("description", "")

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
    output_file = comprehensive_dir / f"{category}_{{timestamp}}.json"

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(comprehensive_articles, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {{len(comprehensive_articles)}} articles with comprehensive summaries to {{output_file}}")
    print(f"✅ Comprehensive summaries created for {{len(comprehensive_articles)}} articles!")

if __name__ == "__main__":
    main()
'''

    temp_script_path = f"temp_process_{category}.py"
    with open(temp_script_path, 'w') as f:
        f.write(script_content)

    return temp_script_path

if __name__ == "__main__":
    main()