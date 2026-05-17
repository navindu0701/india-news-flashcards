# Daily News Aggregator: Geopolitics & Economics

A daily automated news collector that gathers articles on geopolitics and economics, translates them to Hindi, creates simplified summaries, and generates markdown files for easy reading.

## Project Structure

```
geopolitics-economics-news/
├── data/                    # Collected news data
│   ├── raw/                # Original articles
│   ├── translated/         # Hindi translations
│   └── simplified/         # Simplified versions
├── scripts/                 # Automation scripts
│   ├── fetch_news.py       # Fetch articles from APIs
│   ├── translate.py        # Translate to Hindi
│   ├── simplify.py         # Simplify content
│   └── generate_report.py  # Generate markdown reports
├── reports/                 # Daily markdown reports
├── requirements.txt        # Python dependencies
└── config.yaml            # Configuration file

```

## Features

- 🌍 Daily news collection from multiple sources
- 🇮🇳 Automatic translation to Hindi
- 📱 Simplified summaries for easy reading
- 📄 Organized markdown reports with timestamps
- 🤖 Fully automated daily collection (via scheduling)

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Configure API keys in `config.yaml`
3. Run manually: `python scripts/fetch_news.py`
4. Or schedule daily runs using Claude Code `schedule` skill

## News Categories

- **Geopolitics**: International relations, conflicts, diplomacy, trade wars
- **Economics**: Markets, inflation, GDP, employment, central banks

## Output Format

Each day generates a markdown file with:
- Original article links
- English summaries
- Hindi translations
- Simplified version for quick reading
- Categorized by topic
