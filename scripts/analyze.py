#!/usr/bin/env python3
"""
Analyze geopolitics articles using Google Gemini API (via google-genai).
Produces structured JSON with historical context, insights, and Hindi summaries.
"""

import json
import re
import os
from pathlib import Path
from datetime import datetime
from typing import Optional

from google import genai

# Initialize Gemini client (expects GEMINI_API_KEY environment variable)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set. Get a free key at https://aistudio.google.com/apikey")

client = genai.Client(api_key=api_key)

# Output directory for analyzed articles
WEB_CONTENT_DIR = Path(__file__).parent.parent / "web" / "content" / "articles"

# Reject articles from these domains (press releases, earnings reports, academic papers)
REJECT_DOMAINS = [
    "plos.org",
    "globenewswire.com",
    "businesswire.com",
    "prnewswire.com",
    "accesswire.com",
    "einpresswire.com",
    "freerepublic.com",
    "sec.gov",
    "finance.yahoo.com",
]

# Keywords for geopolitics relevance scoring
GEOPOLITICS_KEYWORDS = {
    "high": [
        "india",
        "pakistan",
        "china",
        "modi",
        "diplomacy",
        "sanctions",
        "treaty",
        "military",
        "nuclear",
        "border",
        "geopolit",
        "foreign policy",
        "prime minister",
        "trade war",
        "rbi",
        "rupee",
        "gdp",
        "inflation",
        "conflict",
        "war",
        "election",
    ],
    "medium": [
        "government",
        "minister",
        "economy",
        "trade",
        "energy",
        "oil",
        "alliance",
        "nato",
        "un",
        "wto",
        "imf",
        "g20",
        "quad",
        "asean",
    ],
}


SYSTEM_PROMPT = """You are a geopolitics editor and journalist writing for an Indian news analysis publication aimed at educated general readers who are NOT experts in foreign policy. Your readers are students, working professionals, and curious citizens who want to understand world events in plain language.

Your job is to analyze a news article and produce a structured briefing as a valid JSON object. You MUST follow these rules without exception:

LANGUAGE RULES:
- Write "what_happened", "why_it_matters", "historical_context", and "what_to_watch" in simple, clear English with no jargon. Write as if explaining to a smart 22-year-old with no background in the topic.
- "hindi_summary" must be a natural, readable Hindi paragraph — written as a journalist would write for a Hindi newspaper. Do NOT mechanically translate the English. Write it fresh in simple but professional Hindi. Use conversational Devanagari prose. Never use "[+N chars]" or English words in brackets.

CONTENT RULES:
- "what_happened": 2-3 sentences. State the core event and who is involved. No speculation.
- "why_it_matters": 2-3 sentences. Explain why this matters to India, the region, or the world. Be specific about stakes and impact.
- "historical_context": 2-4 paragraphs. This is CRITICAL. Explain the ROOT CAUSES going back years or decades. Do NOT just summarize recent events. A reader who knows nothing about this topic should understand how we got here. Include key dates and previous incidents that led to this.
- "key_players": List 2-5 people or organizations. For each: full name, their formal role/title, and one sentence on what they want or why they matter in this story.
- "what_to_watch": 3-5 forward-looking signals. What should a reader watch for in the next weeks or months? Be specific — name events, dates, or thresholds where possible.
- "headline": Rewrite the original title as a plain-English question or statement that a non-expert would understand. Question format is preferred (e.g., "Why is India worried about Pakistan's new military deal with Russia?"). Make it punchy and clear.
- "region": Geographic region (e.g., "South Asia", "Middle East", "Indo-Pacific", "Europe").
- "tags": 2-4 topic tags (e.g., ["security", "trade"], ["diplomacy", "military"]).
- "difficulty": "beginner" (no prior knowledge needed), "intermediate" (assumes some regional awareness), or "advanced" (requires specialist context).
- "india_relevance": "direct" if India is a main actor, "regional" if it affects India's neighborhood (South Asia, Indo-Pacific, Gulf), or "global" if it's international context India cares about.
- "reading_time_minutes": Estimate based on total output word count. Round to nearest integer.

STRICT PROHIBITIONS:
- Never include HTML tags (<div>, <ul>, <li>, etc.) in any field
- Never include "[+NNNN chars]" or similar truncation artifacts
- Never copy the raw article description verbatim — always rewrite
- If you do not have enough information to write historical_context with at least 2 real paragraphs of root causes, set historical_context to null
- If the article is a press release, earnings report, product announcement, or academic paper with zero geopolitical significance, return {"reject": true} as your entire response

EXAMPLE OUTPUT STRUCTURE (follow this format exactly):
{
  "headline": "Why are India and Pakistan tensions rising again?",
  "region": "South Asia",
  "india_relevance": "direct",
  "tags": ["security", "diplomacy"],
  "what_happened": "Pakistan conducted military exercises near the border yesterday. India responded with its own show of force. Both sides blamed the other for starting tensions.",
  "why_it_matters": "Border clashes could escalate into a larger conflict. Both countries have nuclear weapons, making even small incidents dangerous. Economic ties between India and Pakistan are already weak.",
  "historical_context": "India and Pakistan have disputed the Kashmir region since 1947 when both countries gained independence. The Line of Control (LoC) was established in 1949 as the de facto border. There have been three wars between the countries in 1947, 1965, and 1971...",
  "key_players": [
    {"name": "Narendra Modi", "role": "Prime Minister of India", "position": "Responsible for India's military and diplomatic response"},
    {"name": "Shehbaz Sharif", "role": "Prime Minister of Pakistan", "position": "Faces domestic pressure to appear strong against India"}
  ],
  "what_to_watch": ["Military movements along LoC in next 48 hours", "Official statements from Foreign Ministers", "International calls for de-escalation from US and UN", "Possible emergency bilateral talks"],
  "difficulty": "intermediate",
  "reading_time_minutes": 5,
  "hindi_summary": "भारत और पाकिस्तान के बीच सीमा पर फिर से तनाव बढ़ गया है। पाकिस्तान ने कल सेना के अभ्यास किए, जिसके जवाब में भारत ने भी अपना दिखावा किया। दोनों देश एक-दूसरे को दोष दे रहे हैं। यह खतरनाक है क्योंकि दोनों के पास परमाणु हथियार हैं। 1947 से ही भारत और पाकिस्तान कश्मीर पर विवाद कर रहे हैं..."
}"""


def load_latest_raw_articles(category: str) -> list[dict]:
    """Load the latest raw articles from data/raw/"""
    data_dir = Path(__file__).parent.parent / "data" / "raw"
    files = sorted(data_dir.glob(f"{category}_*.json"), reverse=True)
    if not files:
        print(f"No raw articles found for {category}")
        return []
    with open(files[0], "r", encoding="utf-8") as f:
        return json.load(f)


def should_reject_article(article: dict) -> bool:
    """Check if article should be rejected before API call"""
    # Check domain
    url = article.get("url", "").lower()
    for domain in REJECT_DOMAINS:
        if domain in url:
            return True

    # Check relevance score
    title = article.get("title", "").lower()
    description = article.get("description", "").lower()
    full_text = f"{title} {description}"

    score = 0
    for keyword in GEOPOLITICS_KEYWORDS["high"]:
        score += 2 * full_text.count(keyword)
    for keyword in GEOPOLITICS_KEYWORDS["medium"]:
        score += full_text.count(keyword)

    return score < 3


def make_slug(title: str, published_at: str) -> str:
    """Generate URL-safe slug from title and date"""
    date_part = published_at[:10]  # "2026-04-12"
    # Remove non-alphanumeric, keep hyphens, convert to lowercase
    title_part = re.sub(r"[^a-z0-9]+", "-", title.lower())[:50].strip("-")
    return f"{date_part}-{title_part}"


def clean_article_text(text: str) -> str:
    """Remove HTML tags and truncation markers"""
    if not text:
        return ""
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    # Remove truncation markers like [+1234 chars]
    text = re.sub(r"\[\+\d+\s+chars?\]", "", text)
    return text.strip()


def build_user_message(article: dict) -> str:
    """Build the user message for Gemini API call"""
    title = article.get("title", "")
    description = article.get("description", "") or ""
    content_raw = article.get("content", "") or ""

    # Clean the content
    content_clean = clean_article_text(content_raw)
    description_clean = clean_article_text(description)

    source_name = article.get("source", {}).get("name", "Unknown")
    url = article.get("url", "")
    published = article.get("publishedAt", "")

    return f"""SOURCE: {source_name}
PUBLISHED: {published}
URL: {url}

TITLE: {title}

DESCRIPTION:
{description_clean}

ARTICLE CONTENT (may be truncated by NewsAPI):
{content_clean if content_clean else "(No content available — rely on title and description only)"}

Please analyze this article and produce the structured briefing in JSON format following the schema and rules provided in the system prompt. Return ONLY valid JSON, nothing else."""


def analyze_article(article: dict) -> Optional[dict]:
    """Call Gemini API to analyze article"""
    user_msg = build_user_message(article)

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"{SYSTEM_PROMPT}\n\n{user_msg}",
        )

        text = response.text

        # Extract JSON from response (handle potential markdown wrapping)
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]

        # Parse the JSON response
        data = json.loads(text.strip())

        # Check if Gemini rejected the article
        if data.get("reject"):
            return None

        # Add slug and source
        data["slug"] = make_slug(
            data.get("headline", "untitled"), article.get("publishedAt", "")
        )
        data["date"] = article.get("publishedAt", "")
        data["source"] = {
            "name": article.get("source", {}).get("name", "Unknown"),
            "url": article.get("url", ""),
        }

        return data

    except Exception as e:
        title = article.get("title", "")[:60]
        print(f"  ❌ Error analyzing '{title}': {e}")
        return None


def slug_exists(slug: str) -> bool:
    """Check if slug already exists to avoid re-processing"""
    return (WEB_CONTENT_DIR / f"{slug}.json").exists()


def write_article(data: dict) -> None:
    """Write analyzed article to JSON file"""
    WEB_CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    slug = data["slug"]
    path = WEB_CONTENT_DIR / f"{slug}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def write_index(articles: list[dict]) -> None:
    """Write index file for all articles"""
    index = []
    for a in articles:
        # Extract first sentence for teaser
        what_happened = a.get("what_happened") or ""
        teaser = what_happened.split(".")[0] + "." if what_happened else ""

        index.append(
            {
                "slug": a["slug"],
                "headline": a["headline"],
                "region": a["region"],
                "india_relevance": a["india_relevance"],
                "tags": a["tags"],
                "date": a["date"],
                "source": a["source"],
                "difficulty": a["difficulty"],
                "reading_time_minutes": a["reading_time_minutes"],
                "teaser": teaser,
            }
        )

    # Sort newest first
    index.sort(key=lambda x: x["date"], reverse=True)

    # Write index
    WEB_CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    index_path = WEB_CONTENT_DIR / "index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Wrote index with {len(index)} articles to {index_path}")


def main():
    """Main analysis pipeline"""
    print("\n🔍 Analyzing geopolitics articles with Google Gemini API...\n")

    # Load raw articles
    articles = load_latest_raw_articles("geopolitics")
    if not articles:
        print("❌ No raw articles found. Run fetch_news.py first.")
        return

    print(f"📚 Loaded {len(articles)} raw articles\n")

    # Pre-filter articles
    to_analyze = []
    rejected_count = 0
    for article in articles:
        if should_reject_article(article):
            rejected_count += 1
        else:
            to_analyze.append(article)

    print(f"✂️  Pre-filtered: {rejected_count} rejected (press releases, etc.)")
    print(f"📋 {len(to_analyze)} articles ready for analysis\n")

    # Analyze each article
    analyzed_articles = []
    for i, article in enumerate(to_analyze, 1):
        title = article.get("title", "")[:70]
        print(f"[{i}/{len(to_analyze)}] Analyzing: {title}...")

        # Skip if already processed
        tentative_slug = make_slug(
            article.get("title", ""), article.get("publishedAt", "")
        )
        if slug_exists(tentative_slug):
            print(f"  ⏭️  Already processed, skipping")
            continue

        # Analyze with Gemini
        analyzed = analyze_article(article)
        if analyzed:
            analyzed_articles.append(analyzed)
            write_article(analyzed)
            print(f"  ✅ Analyzed and saved")
        else:
            print(f"  ⏭️  Rejected by Gemini")

        # Small delay to respect rate limits
        import time

        time.sleep(0.5)

    # Write index
    if analyzed_articles:
        write_index(analyzed_articles)
        print(f"\n📊 Analysis complete: {len(analyzed_articles)} articles")
    else:
        print("\n⚠️  No articles were analyzed")


if __name__ == "__main__":
    main()
