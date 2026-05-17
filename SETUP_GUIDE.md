# Setup Guide: India Geopolitics Analysis Platform

This is a scalable, production-ready news analysis platform combining Python (Claude API) + Next.js (Vercel).

## Prerequisites

✅ **You should already have:**
- NewsAPI key (in `config.yaml`)
- Python 3.9+
- Node.js 18+
- Git
- A Vercel account (for deployment)

❌ **You still need:**
- Google Gemini API key (free, get at https://aistudio.google.com/apikey)

---

## Setup Steps

### Step 1: Get Google Gemini API Key (Free!)

1. Go to https://aistudio.google.com/apikey
2. Sign in with your Google account (or create one)
3. Click "Create API key"
4. Copy the API key (looks like `AIza...`)

### Step 2: Set Environment Variable

```bash
export GEMINI_API_KEY="AIza-YOUR_KEY_HERE"
```

**On macOS/Linux:** Add to `~/.zshrc` or `~/.bashrc` to persist:
```bash
echo 'export GEMINI_API_KEY="AIza-YOUR_KEY_HERE"' >> ~/.zshrc
source ~/.zshrc
```

**On Windows:** Set it in System Environment Variables.

### Step 3: Install Python Dependencies

```bash
cd "/Users/navindu/LBS Claude/geopolitics-economics-news"
pip install -r requirements.txt
```

### Step 4: Run the Pipeline

```bash
python scripts/main.py
```

**What happens:**
1. Fetches 15 India-focused geopolitics articles from NewsAPI
2. Pre-filters out press releases and off-topic articles
3. Calls Claude API to generate structured analysis
4. Writes JSON files to `web/content/articles/`
5. Generates `web/content/articles/index.json`

**Output:**
- `web/content/articles/index.json` — metadata for all articles
- `web/content/articles/{slug}.json` — each analyzed article

### Step 5: View the Website Locally

```bash
cd web
npm run dev
```

Open http://localhost:3000 in your browser. You should see:
- Articles grouped by India relevance (Direct → Regional → Global)
- Each article with "What Happened", "Why It Matters", "Historical Context", "Key Players", "What to Watch"
- Hindi toggle for each article

### Step 6: Deploy to Vercel

#### Option A: Deploy from GitHub (Recommended)

1. Push to GitHub:
   ```bash
   cd "/Users/navindu/LBS Claude/geopolitics-economics-news"
   git init
   git add .
   git commit -m "Initial commit: geopolitics analysis platform"
   git remote add origin https://github.com/YOUR_USERNAME/geopolitics-news
   git push -u origin main
   ```

2. Go to https://vercel.com/new
3. Import the GitHub repository
4. **Important:** Set the root directory to `web/`
5. Leave environment variables blank (no need for ANTHROPIC_API_KEY on Vercel)
6. Deploy!

#### Option B: Deploy Directly

```bash
cd web
npm install -g vercel
vercel
```

---

## Daily Workflow

### Manual Run (Recommended for Free Tier)

Run this command every day to get fresh analysis:

```bash
cd "/Users/navindu/LBS Claude/geopolitics-economics-news"
python scripts/main.py
git add web/content/articles/
git commit -m "Daily news update: $(date +%Y-%m-%d)"
git push
```

Vercel will automatically rebuild and deploy the new content within 2 minutes.

### Automated with GitHub Actions (Optional)

Create `.github/workflows/daily-news.yml`:

```yaml
name: Daily News Update

on:
  schedule:
    - cron: '30 2 * * *'  # 8 AM IST (2:30 AM UTC)

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: python scripts/main.py
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
      - run: git config user.name "News Bot" && git config user.email "bot@example.com"
      - run: git add web/content/articles/ && git commit -m "Daily news: $(date)" && git push
```

Then add `GEMINI_API_KEY` to GitHub Secrets (Settings → Secrets and variables → Actions → New repository secret).

---

## Architecture

```
Python Pipeline                    Next.js Frontend
┌──────────────────┐             ┌──────────────────┐
│  fetch_news.py   │             │  app/page.tsx    │
│  (NewsAPI)       │             │  (Homepage)      │
└──────┬───────────┘             └──────────────────┘
       │                                  │
       ├──→ data/raw/                     │
       │    geopolitics_*.json            │
       │                                  │
│      └──→ analyze.py            │
       │  (Claude API)            │
       │  - Pre-filters articles   │
       │  - Generates structured JSON
       │  - Adds What/Why/Historical Context
       │  - Translates to Hindi
       │                           │
       └──→ web/content/articles/  │
            ├── index.json         │
            └── {slug}.json  ──────┤
                                   │
                                   ├──→ ArticleCard (preview)
                                   │
                                   ├──→ ArticleDetail (full article)
                                   │    - What Happened
                                   │    - Why It Matters
                                   │    - Historical Context
                                   │    - Key Players
                                   │    - What to Watch
                                   │    - Hindi Toggle
                                   │
                                   └──→ Vercel CDN
                                        (Fast, global)
```

---

## Troubleshooting

### API Key Not Found
```
Error: GEMINI_API_KEY environment variable not set
```
→ Run: `export GEMINI_API_KEY="AIza-YOUR_KEY"` (get free key at https://aistudio.google.com/apikey)

### Rate Limit Error
```
Error: 429 - You exceeded your current quota
```
→ Gemini free tier resets daily. If you hit the limit, wait until tomorrow or upgrade to paid plan (starts at $5-10/month).

### No Articles Generated
→ Check that `scripts/analyze.py` didn't reject all articles as off-topic
→ Run with more geopolitics keywords in `config.yaml`

### Build Fails on Vercel
→ Make sure root directory is set to `web/` in Vercel project settings
→ Check that `web/content/articles/` directory exists (even if empty)

---

## Customization

### Change Topics
Edit `config.yaml`:
```yaml
search_keywords:
  geopolitics:
    - "India China border"
    - "your-custom-keyword"
```

### Change Summary Tone
Edit `scripts/analyze.py` → `SYSTEM_PROMPT` variable

### Change Article Template
Edit `web/components/ArticleDetail.tsx`

### Change Site Branding
Edit `web/app/layout.tsx` (header)

---

## Cost Breakdown (Monthly)

| Service | Free Tier | Cost |
|---------|-----------|------|
| NewsAPI | ✅ 100 req/day | $0 |
| Google Gemini API | ✅ Limited free tier | $0-10 |
| Vercel | ✅ Hobby plan | $0 |
| **Total** | | **$0-10/month** |

**Note:** Gemini free tier has daily quotas. For consistent daily updates, a paid plan ($5-10/month) is recommended.

---

## Next Steps

1. ✅ Add Anthropic API credits
2. ✅ Run `python scripts/main.py` to generate content
3. ✅ Test locally: `cd web && npm run dev`
4. ✅ Deploy to Vercel
5. ✅ Set up daily automation (GitHub Actions or local cron)
6. ✅ Share the live link!

---

## Support

- **NewsAPI issues:** https://newsapi.org/docs
- **Claude API issues:** https://docs.anthropic.com
- **Next.js issues:** https://nextjs.org/docs
- **Vercel deployment:** https://vercel.com/docs
