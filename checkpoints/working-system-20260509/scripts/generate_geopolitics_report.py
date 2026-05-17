#!/usr/bin/env python3
"""
Generate a comprehensive geopolitics-focused report
with detailed 1-2 paragraph summaries and India focus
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

def load_comprehensive_articles():
    """Load the latest comprehensive geopolitics articles"""
    data_dir = Path(__file__).parent.parent / "data" / "comprehensive"
    files = sorted(data_dir.glob("geopolitics_*.json"), reverse=True)

    if not files:
        print("No comprehensive articles found")
        return []

    latest_file = files[0]
    with open(latest_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_article_category(article):
    """Determine if article is India-focused"""
    title = article.get('title', '').lower()
    description = article.get('description', '').lower()
    content = article.get('content', '').lower()

    full_text = f"{title} {description} {content}"

    # Keywords indicating India-focused content
    india_keywords = [
        'india', 'indian', 'delhi', 'new delhi', 'mumbai', 'pakistan',
        'china', 'border', 'modi', 'rupee', 'rbi', 'hindi', 'hindi',
        'indo-pacific', 'quad', 'south asia', 'lok sabha', 'rajya sabha'
    ]

    india_mentions = sum(1 for keyword in india_keywords if keyword in full_text)

    if india_mentions >= 2:
        return "🇮🇳 India-Focused"
    elif any(keyword in full_text for keyword in ['india', 'indian', 'pakistan', 'delhi']):
        return "🌏 India-Relevant"
    else:
        return "🌍 Global"

def create_article_section(article, index):
    """Create markdown section for comprehensive article"""
    title = article.get("title", "")
    summary_en = article.get("comprehensive_summary_en", "")
    summary_hi = article.get("comprehensive_summary_hi", "")
    source = article.get("source", {}).get("name", "Unknown")
    url = article.get("url", "")
    published_at = article.get("publishedAt", "")
    category = get_article_category(article)

    # Create detailed article section
    section = f"""### {index}. {title}

**Category:** {category}

**Summary:**
{summary_en}

**हिंदी सारांश (Hindi):**
{summary_hi}

---

**📰 Source:** {source}
**📅 Published:** {published_at}
**🔗 Read Full Article:** [{title}]({url})

---

"""
    return section, category

def categorize_articles(articles):
    """Categorize articles by focus"""
    india_focused = []
    india_relevant = []
    global_news = []

    for article in articles:
        category = get_article_category(article)
        if "India-Focused" in category:
            india_focused.append(article)
        elif "India-Relevant" in category:
            india_relevant.append(article)
        else:
            global_news.append(article)

    return india_focused, india_relevant, global_news

def generate_markdown_report(articles):
    """Generate comprehensive geopolitics report"""
    report_date = datetime.now().strftime("%Y-%m-%d")
    report_time = datetime.now().strftime("%H:%M:%S")

    # Categorize articles
    india_focused, india_relevant, global_news = categorize_articles(articles)

    markdown = f"""# India-Focused Geopolitics Report
**Generated:** {report_date} at {report_time} IST

---

## 📋 Overview

This comprehensive report covers geopolitical developments with a focus on India's interests and regional dynamics. Each article includes detailed 1-2 paragraph summaries to capture key facts and information without missing important details.

**Total Articles:** {len(articles)}
- 🇮🇳 India-Focused: {len(india_focused)}
- 🌏 India-Relevant: {len(india_relevant)}
- 🌍 Global Context: {len(global_news)}

---

## 🇮🇳 India-Focused Geopolitics

"""

    # Add India-focused articles with detailed summaries
    for i, article in enumerate(india_focused, 1):
        section, _ = create_article_section(article, i)
        markdown += section

    # Add India-relevant articles
    if india_relevant:
        markdown += f"""
---

## 🌏 India-Relevant Regional News

"""
        for i, article in enumerate(india_relevant, 1):
            section, _ = create_article_section(article, i)
            markdown += section

    # Add global context
    if global_news:
        markdown += f"""
---

## 🌍 Global Geopolitical Context

(Understanding global developments important for India's strategic interests)

"""
        for i, article in enumerate(global_news, 1):
            section, _ = create_article_section(article, i)
            markdown += section

    # Add summary and insights
    markdown += f"""
---

## 📊 Key Takeaways

- **India-Focused Stories:** {len(india_focused)} articles directly concerning India's interests
- **Regional Developments:** {len(india_relevant)} articles relevant to India's region (South Asia, Indo-Pacific)
- **Global Context:** {len(global_news)} articles providing global geopolitical context

All summaries are provided in both English and हिंदी (Hindi) for accessibility.

---

## 📝 Report Methodology

- **Sources:** NewsAPI aggregating from {len(set(a.get('source', {}).get('name', '') for a in articles))} unique news outlets
- **Coverage:** Latest 24-48 hours of geopolitical news
- **Focus:** India-centric geopolitical analysis with global context
- **Summaries:** Comprehensive 1-2 paragraph summaries capturing key facts and context
- **Languages:** English and Hindi

---

## 🔔 How to Use This Report

1. **Start with India-Focused section** for direct news affecting India
2. **Review India-Relevant stories** to understand regional developments
3. **Check Global Context** to understand international background
4. **Use Hindi summaries** for accessibility in Hindi-speaking communities

---

**Report ID:** {report_date}-{datetime.now().strftime("%H%M%S")}
**Last Updated:** {report_time} IST

---
"""

    return markdown, report_date

def save_report(markdown, report_date):
    """Save report to markdown file"""
    reports_dir = Path(__file__).parent.parent / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Create geopolitics-specific report
    filename = reports_dir / f"geopolitics_report_{report_date}.md"

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(markdown)

    print(f"✅ Geopolitics report saved to {filename}")
    return filename

def main():
    """Generate geopolitics report"""
    print("\n📄 Generating comprehensive geopolitics report with India focus...\n")

    articles = load_comprehensive_articles()
    if not articles:
        print("❌ No articles found. Run comprehensive_summary.py first.")
        return

    markdown, report_date = generate_markdown_report(articles)
    filename = save_report(markdown, report_date)

    print(f"\n📊 Report Summary:")
    print(f"   - Total geopolitics articles: {len(articles)}")
    print(f"   - File location: {filename}")
    print(f"   - Report covers India-focused, relevant, and global context")

if __name__ == "__main__":
    main()
