#!/usr/bin/env python3
"""
Generate daily markdown reports from simplified articles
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

def load_simplified_articles(category):
    """Load the latest simplified articles"""
    data_dir = Path(__file__).parent.parent / "data" / "simplified"
    files = sorted(data_dir.glob(f"{category}_*.json"), reverse=True)

    if not files:
        return []

    latest_file = files[0]
    with open(latest_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def create_article_section(article, index):
    """Create markdown section for an article"""
    title = article.get("title", "")
    title_hi = article.get("title_hi", "")
    summary_en = article.get("summary_en", "")
    summary_hi = article.get("summary_hi", "")
    source = article.get("source", "Unknown")
    url = article.get("url", "")
    published_at = article.get("published_at", "")

    section = f"""### {index}. {title}

**English Summary:**
{summary_en}

**हिंदी सारांश (Hindi Summary):**
{summary_hi}

- **Source:** {source}
- **Published:** {published_at}
- **Read more:** [{url}]({url})

---
"""
    return section

def generate_markdown_report(geopolitics, economics):
    """Generate markdown report"""
    report_date = datetime.now().strftime("%Y-%m-%d")
    report_time = datetime.now().strftime("%H:%M:%S")

    markdown = f"""# Daily News Report: Geopolitics & Economics
**Generated:** {report_date} at {report_time}

---

## 📋 Overview

This report contains simplified summaries of the latest news on **Geopolitics** and **Economics**. Each article is available in both English and Hindi (हिंदी) for your convenience.

**Total Articles:** {len(geopolitics) + len(economics)}
- 🌍 Geopolitics: {len(geopolitics)}
- 💹 Economics: {len(economics)}

---

## 🌍 Geopolitics News

"""

    for i, article in enumerate(geopolitics, 1):
        markdown += create_article_section(article, i)

    markdown += """
---

## 💹 Economics News

"""

    for i, article in enumerate(economics, 1):
        markdown += create_article_section(article, i)

    markdown += f"""
---

## 📝 Notes

- This report is automatically generated daily
- Summaries are simplified for easy reading
- Hindi translations are provided for all content
- Original links are included for more details

**Report ID:** {report_date}-{datetime.now().strftime("%H%M%S")}
"""

    return markdown, report_date

def save_report(markdown, report_date):
    """Save report to markdown file"""
    reports_dir = Path(__file__).parent.parent / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    filename = reports_dir / f"report_{report_date}.md"

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(markdown)

    print(f"✅ Report saved to {filename}")
    return filename

def main():
    """Generate report"""
    print("\n📄 Generating markdown report...")

    geopolitics = load_simplified_articles("geopolitics")
    economics = load_simplified_articles("economics")

    if not geopolitics and not economics:
        print("⚠️  No articles found. Run fetch_news.py, translate.py, and simplify.py first.")
        return

    markdown, report_date = generate_markdown_report(geopolitics, economics)
    filename = save_report(markdown, report_date)

    print(f"\n📊 Report Summary:")
    print(f"   - Geopolitics articles: {len(geopolitics)}")
    print(f"   - Economics articles: {len(economics)}")
    print(f"   - File location: {filename}")

if __name__ == "__main__":
    main()
