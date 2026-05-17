#!/usr/bin/env python3
"""
Main orchestration script for the news aggregator
Runs the new pipeline: fetch -> analyze (Claude API)
"""

import sys
import subprocess
from pathlib import Path

def run_script(script_name):
    """Run a Python script and handle errors"""
    script_path = Path(__file__).parent / script_name
    print(f"\n{'='*60}")
    print(f"Running: {script_name}")
    print(f"{'='*60}\n")

    try:
        result = subprocess.run([sys.executable, str(script_path)], check=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running {script_name}: {e}")
        return False

def main():
    """Run the complete pipeline"""
    print("\n🚀 Starting Geopolitics News Analysis Pipeline\n")

    scripts = [
        ("fetch_news.py", "Fetch geopolitics articles from NewsAPI"),
        ("analyze.py", "Analyze with Claude API + generate JSON"),
    ]

    completed = 0
    for script, description in scripts:
        print(f"\n[{completed + 1}/{len(scripts)}] {description}")
        if run_script(script):
            completed += 1
        else:
            print(f"\n⚠️  Stopping pipeline due to error in {script}")
            break

    print(f"\n{'='*60}")
    if completed == len(scripts):
        print("✅ Pipeline completed successfully!")
        print(f"\n📊 All {len(scripts)} steps completed:")
        for script, description in scripts:
            print(f"   ✓ {description}")
        print("\n📁 Articles saved to: web/content/articles/")
        print("🚀 Next: Set up the Next.js frontend and deploy to Vercel")
    else:
        print(f"⚠️  Pipeline incomplete: {completed}/{len(scripts)} steps completed")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
