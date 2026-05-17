# Project Overview: Daily News Aggregator

## 🎯 What This Project Does

This is a **fully automated daily news aggregator** that:

1. **Fetches** latest articles on geopolitics and economics from multiple sources
2. **Translates** all content to Hindi (हिंदी)
3. **Simplifies** articles into easy-to-read 2-3 sentence summaries
4. **Generates** beautifully formatted markdown reports
5. **Organizes** everything in a structured folder system

## 📁 Project Contents

```
📦 geopolitics-economics-news/
│
├── 📖 Documentation Files
│   ├── README.md                    # Full project documentation
│   ├── QUICKSTART.md                # 5-minute setup guide ⭐ START HERE
│   ├── CUSTOMIZATION.md             # How to customize & extend
│   ├── EXAMPLE_REPORT.md            # Sample output format
│   └── PROJECT_OVERVIEW.md          # This file
│
├── 🐍 Python Scripts (in scripts/)
│   ├── main.py                      # Run this to execute everything
│   ├── fetch_news.py                # Fetch articles from NewsAPI
│   ├── translate.py                 # Translate articles to Hindi
│   ├── simplify.py                  # Create simplified summaries
│   └── generate_report.py           # Generate markdown reports
│
├── ⚙️ Configuration & Setup
│   ├── config.yaml                  # Settings (add your API key here)
│   ├── requirements.txt             # Python dependencies
│   ├── setup.sh                     # Run this for initial setup
│   └── .gitignore                   # Git ignore rules
│
├── 📂 Data Folders (created automatically)
│   ├── data/raw/                    # Original article JSON
│   ├── data/translated/             # Hindi translations JSON
│   ├── data/simplified/             # Simplified versions JSON
│   └── reports/                     # Daily markdown reports
```

## 🚀 How to Get Started

### Step 1: Quick Setup (5 minutes)
```bash
cd "/Users/navindu/LBS Claude/geopolitics-economics-news"
bash setup.sh
```

### Step 2: Get Free API Key
- Go to https://newsapi.org
- Sign up (free plan available)
- Copy your API key
- Edit `config.yaml` and paste it

### Step 3: Run the Pipeline
```bash
source venv/bin/activate
python scripts/main.py
```

### Step 4: View Your Report
Open `reports/report_2026-03-31.md` to see your daily news!

## 📊 What You Get

Each day you'll receive a markdown file containing:

```
✅ Geopolitics section
   - International news
   - Diplomatic events
   - Trade/sanctions news
   - Headlines simplified for reading

✅ Economics section
   - Market updates
   - Inflation/interest rates
   - Growth statistics
   - Summaries in plain English

✅ Bilingual content
   - All articles in English
   - All articles translated to हिंदी (Hindi)
   - Easy-to-scan format

✅ Source links
   - Read full article links
   - Publication info
   - Timestamps
```

## 🔄 Workflow

```
1. Fetch News
   ↓
   Raw articles stored in data/raw/

2. Translate
   ↓
   Hindi translations added to data/translated/

3. Simplify
   ↓
   Simplified summaries created in data/simplified/

4. Generate Report
   ↓
   Beautiful markdown saved in reports/
```

## 🛠️ Key Features

| Feature | Details |
|---------|---------|
| **Data Sources** | NewsAPI (can add more) |
| **Languages** | English → Hindi (configurable) |
| **Categories** | Geopolitics, Economics |
| **Simplification** | 2-3 sentence summaries |
| **Format** | Markdown (easy to read/share) |
| **Organization** | Date-based file naming |
| **Automation** | Can run on daily schedule |
| **Customization** | Highly configurable |

## 📝 File Descriptions

### Documentation
- **README.md**: Complete documentation with all features explained
- **QUICKSTART.md**: Fast 5-minute setup guide
- **CUSTOMIZATION.md**: How to customize and extend the project
- **EXAMPLE_REPORT.md**: Sample report showing output format

### Scripts
- **main.py**: Master script that runs the complete pipeline
- **fetch_news.py**: Fetches articles from NewsAPI based on keywords
- **translate.py**: Translates articles to Hindi using Google Translate API
- **simplify.py**: Creates simplified summaries of articles
- **generate_report.py**: Combines everything into a markdown report

### Configuration
- **config.yaml**: All settings (API keys, keywords, languages, etc.)
- **requirements.txt**: All Python package dependencies
- **setup.sh**: Automated setup script for initial installation

## 🎨 Customization Options

The project is highly customizable:

- ✏️ Change search keywords (add different topics)
- 🌐 Change target language (Spanish, French, etc.)
- 📰 Add more news sources (Reuters, Guardian, etc.)
- 📧 Send reports via email or Telegram
- 🗄️ Save to databases (MongoDB, PostgreSQL)
- 🔍 Add more news categories
- ✂️ Adjust summary length
- 📊 Add analytics and statistics

See **CUSTOMIZATION.md** for detailed examples.

## ⏰ Automation

Run daily at 8 AM using Claude Code's schedule skill:
```bash
/schedule --time "08:00" --recurring "python scripts/main.py"
```

Or set up in your system's cron scheduler.

## 💾 Data Management

All data is organized by date:
- **Raw articles**: Keep original content for reference
- **Translations**: Save Hindi versions for curation
- **Simplified**: Final summaries for quick reading
- **Reports**: Daily markdown files for archiving

## 🔒 Security

- API keys stored in `config.yaml` (not committed to git)
- `.gitignore` prevents accidental key leaks
- All external APIs used over HTTPS
- No sensitive data stored locally

## 📚 Learning Resources

### NewsAPI Docs
https://newsapi.org/docs

### Python Libraries Used
- `requests` - HTTP requests
- `pyyaml` - Configuration files
- `googletrans` - Translation
- `beautifulsoup4` - Web scraping
- `feedparser` - RSS feeds

## 🆘 Support & Troubleshooting

Check **QUICKSTART.md** for common issues and solutions:
- API key problems
- Translation errors
- Missing articles
- Permission issues

## 🎯 Next Steps

1. ✅ Follow **QUICKSTART.md** for setup
2. ✅ Get your NewsAPI key (free)
3. ✅ Run first report: `python scripts/main.py`
4. ✅ View your report in `reports/` folder
5. ✅ Set up daily automation (optional)
6. ✅ Customize as needed with **CUSTOMIZATION.md**

## 📞 Need Help?

1. **Setup issues**: Check QUICKSTART.md troubleshooting
2. **Customization**: See CUSTOMIZATION.md for examples
3. **API issues**: Visit https://newsapi.org/account
4. **Script errors**: Check the error message and script comments

---

**You're ready to go!** Start with QUICKSTART.md and run `bash setup.sh` 🚀
