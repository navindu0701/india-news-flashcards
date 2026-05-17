# Quick Start Guide

Get your daily news aggregator up and running in 5 minutes!

## 1. Initial Setup

```bash
cd /Users/navindu/LBS\ Claude/geopolitics-economics-news
bash setup.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Create necessary folders

## 2. Configure API Key

Get a **free NewsAPI key**:
1. Go to https://newsapi.org
2. Sign up for free account
3. Copy your API key

Edit `config.yaml` and replace `YOUR_NEWSAPI_KEY`:
```yaml
news_sources:
  newsapi:
    api_key: "YOUR_ACTUAL_API_KEY_HERE"
```

## 3. Run the Pipeline

```bash
# Activate virtual environment
source venv/bin/activate

# Run the complete pipeline
python scripts/main.py
```

This will:
1. ✅ Fetch latest news on geopolitics and economics
2. ✅ Translate articles to Hindi
3. ✅ Create simplified summaries
4. ✅ Generate markdown report

## 4. View Your Report

Open the generated markdown file:
```bash
open reports/report_$(date +%Y-%m-%d).md
```

Or check the `reports/` folder directly.

---

## 📂 File Structure

```
reports/                          # Daily markdown reports
├── report_2026-03-31.md         # Today's report
└── report_2026-03-30.md         # Yesterday's report

data/
├── raw/                          # Original articles (JSON)
├── translated/                   # Translated to Hindi (JSON)
└── simplified/                   # Simplified versions (JSON)

scripts/
├── main.py                       # Run everything
├── fetch_news.py                 # Get articles
├── translate.py                  # Translate to Hindi
├── simplify.py                   # Create summaries
└── generate_report.py            # Make markdown
```

---

## 🔄 Automate Daily Collection

To run this automatically every day at 8 AM:

```bash
# Using Claude Code schedule skill
/schedule --time "08:00" --recurring "python scripts/main.py"
```

Or manually add to your system's cron:
```bash
# Edit crontab
crontab -e

# Add this line (runs at 8 AM daily)
0 8 * * * cd /Users/navindu/LBS\ Claude/geopolitics-economics-news && source venv/bin/activate && python scripts/main.py
```

---

## 📝 Sample Report

See `EXAMPLE_REPORT.md` for what a generated report looks like!

---

## 🆘 Troubleshooting

### "API key not found" error
- Check you've updated `config.yaml` with your NewsAPI key
- Make sure there are no extra spaces in the key

### "Translation library not available"
- Run: `pip install googletrans`

### No articles fetched
- Check your internet connection
- Verify API key is valid at https://newsapi.org/account

### Permission denied on setup.sh
- Run: `chmod +x setup.sh`

---

## 📚 What You Get

- **Bilingual reports**: English + Hindi
- **Easy reading**: Simplified 2-3 sentence summaries
- **Organized**: Geopolitics and Economics sections
- **Linked**: Original articles for deep reading
- **Automated**: Can run daily on schedule
- **Historical**: All reports saved for reference

---

## 🚀 Next Steps

1. ✅ Run `bash setup.sh`
2. ✅ Add your NewsAPI key to `config.yaml`
3. ✅ Run `python scripts/main.py`
4. ✅ Check `reports/` folder
5. ✅ Set up daily automation (optional)

Happy news aggregating! 📰
