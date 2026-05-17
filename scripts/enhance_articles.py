#!/usr/bin/env python3
"""
Enhance articles with historical context, daily impact, and future expectations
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

def generate_historical_context(article):
    """Generate historical context based on article content"""
    title = article.get("title", "").lower()
    description = article.get("description", "").lower()
    content = (title + " " + description).lower()

    # Template contexts based on common topics
    if any(word in content for word in ["china", "border", "ladakh", "arunachal"]):
        return "India-China relations have been complex since the 1962 war. The Line of Actual Control (LAC) has been a source of tension, with major standoffs in Doklam (2017) and Galwan Valley (2020). Both nations have been working on confidence-building measures while maintaining strong military presence along the disputed borders."

    elif any(word in content for word in ["pakistan", "terror", "kashmir", "loc"]):
        return "India-Pakistan relations have been marked by four wars since 1947, primarily over Kashmir. Cross-border terrorism, particularly post-26/11 Mumbai attacks, has remained a major concern. Despite peace initiatives like the Composite Dialogue, tensions persist over Line of Control violations and terrorism."

    elif any(word in content for word in ["rbi", "monetary policy", "interest rate", "inflation"]):
        return "The Reserve Bank of India has been India's central bank since 1935. Post-2016, it adopted inflation targeting with a mandate to keep inflation around 4%. The repo rate has been the key tool for monetary policy, especially during economic challenges like demonetization (2016) and COVID-19 pandemic."

    elif any(word in content for word in ["startup", "funding", "unicorn", "venture"]):
        return "India's startup ecosystem has grown rapidly since 2014's 'Startup India' initiative. From fewer than 10 unicorns in 2018, India now has 100+ unicorns. The Digital India mission and increasing smartphone penetration have created a foundation for tech innovation across fintech, edtech, and e-commerce."

    elif any(word in content for word in ["isro", "space", "satellite", "mission"]):
        return "ISRO, founded in 1969, has achieved remarkable success with cost-effective space missions. The Mangalyaan Mars mission (2014) made India the first nation to reach Mars orbit in its first attempt. Chandrayaan missions and the recent Aditya-L1 solar mission showcase India's growing space capabilities."

    elif any(word in content for word in ["cricket", "ipl", "bcci", "world cup"]):
        return "Cricket has been central to Indian sports culture since the colonial era. The 1983 World Cup victory transformed cricket's popularity. The IPL, launched in 2008, revolutionized cricket economics and created a massive entertainment industry, making it one of the world's richest sporting leagues."

    elif any(word in content for word in ["bollywood", "cinema", "film", "entertainment"]):
        return "Indian cinema, led by Bollywood, is the world's largest film industry by output. From mythological films in the 1930s to the golden age of the 1950s-70s, and the modern commercial cinema post-1990s economic liberalization, films have shaped Indian cultural identity and soft power globally."

    elif any(word in content for word in ["renewable energy", "solar", "climate", "carbon"]):
        return "India committed to ambitious climate goals at COP21 Paris (2015), targeting 500 GW renewable capacity by 2030. The country has become the world's fourth-largest renewable energy producer. Solar capacity has grown from 2.6 GW in 2014 to over 70 GW by 2024."

    else:
        return "This development is part of India's evolving role in global affairs as the world's largest democracy and fastest-growing major economy. India's policy decisions increasingly impact regional stability and global economic trends."

def generate_daily_impact(article):
    """Generate daily life impact based on article content"""
    title = article.get("title", "").lower()
    description = article.get("description", "").lower()
    content = (title + " " + description).lower()

    if any(word in content for word in ["rbi", "monetary policy", "interest rate", "repo rate"]):
        return "💰 Banking Impact: Changes in RBI rates directly affect your loan EMIs, fixed deposit returns, and credit card interest rates. Higher rates mean costlier loans but better savings returns."

    elif any(word in content for word in ["inflation", "price", "cost", "rupee"]):
        return "🛒 Shopping Impact: Inflation affects prices of daily essentials like food, fuel, and housing. A weaker rupee makes imported goods (electronics, cars, fuel) more expensive."

    elif any(word in content for word in ["fuel", "petrol", "diesel", "crude oil"]):
        return "⛽ Transportation Impact: Fuel price changes affect daily commute costs, delivery charges, and overall transportation expenses. This ripples through food prices and service costs."

    elif any(word in content for word in ["stock market", "sensex", "nifty", "trading"]):
        return "📈 Investment Impact: Stock market movements affect your mutual funds, pension funds, and investment portfolios. Market volatility can impact retirement savings and wealth creation plans."

    elif any(word in content for word in ["5g", "telecom", "internet", "digital"]):
        return "📱 Digital Impact: Telecom policy changes affect your mobile bills, internet speeds, and access to digital services. New technologies can improve connectivity but may also change service pricing."

    elif any(word in content for word in ["education", "exam", "university", "student"]):
        return "🎓 Education Impact: Educational policies affect admission processes, fee structures, and job market requirements. Students and parents need to adapt to changing academic landscapes."

    elif any(word in content for word in ["health", "medical", "hospital", "medicine"]):
        return "🏥 Healthcare Impact: Healthcare policies affect medical costs, insurance coverage, and access to treatments. New medical developments can improve health outcomes but may change costs."

    elif any(word in content for word in ["tax", "gst", "income tax", "compliance"]):
        return "💳 Tax Impact: Tax policy changes directly affect your take-home salary, business compliance costs, and product prices through GST modifications."

    elif any(word in content for word in ["transport", "railway", "metro", "airport"]):
        return "🚆 Travel Impact: Infrastructure developments affect daily commute, travel costs, and accessibility. New transport projects can reduce travel time but may temporarily cause disruptions."

    else:
        return "🏛️ Civic Impact: Government policies and international relations shape the broader environment for business, employment, and social development that affects long-term opportunities and challenges."

def generate_future_expectations(article):
    """Generate future expectations based on article content"""
    title = article.get("title", "").lower()
    description = article.get("description", "").lower()
    content = (title + " " + description).lower()

    if any(word in content for word in ["china", "border", "geopolitics"]):
        return "🔮 Expected Developments: Watch for diplomatic dialogue outcomes, military infrastructure developments along LAC, and trade relationship evolution. India-China economic ties and border management mechanisms will likely see gradual improvements."

    elif any(word in content for word in ["technology", "ai", "startup", "innovation"]):
        return "🔮 Expected Developments: Anticipate increased government support for tech innovation, new regulatory frameworks for AI and data protection, and growing international partnerships in technology transfer and skill development."

    elif any(word in content for word in ["economic policy", "rbi", "monetary"]):
        return "🔮 Expected Developments: Monitor upcoming RBI policy meetings, inflation trajectory, and global economic conditions. Interest rate decisions will depend on inflation control and economic growth balance."

    elif any(word in content for word in ["renewable energy", "climate", "environment"]):
        return "🔮 Expected Developments: Expect accelerated clean energy investments, new environmental regulations, and international climate cooperation agreements. Solar and wind capacity expansion will continue aggressively."

    elif any(word in content for word in ["space", "isro", "satellite"]):
        return "🔮 Expected Developments: Look for upcoming lunar missions, human spaceflight programs, and commercial satellite launches. India aims to establish a space station and increase its share in global space economy."

    elif any(word in content for word in ["trade", "export", "fta", "international"]):
        return "🔮 Expected Developments: New trade agreements, particularly with EU and UK, are in progress. Export promotion schemes and 'Make in India' initiatives will likely expand to more sectors."

    elif any(word in content for word in ["digital", "fintech", "payment"]):
        return "🔮 Expected Developments: Digital payment adoption will increase, new fintech regulations will emerge, and central bank digital currency (CBDC) pilots will expand. Financial inclusion through technology will accelerate."

    elif any(word in content for word in ["infrastructure", "transport", "development"]):
        return "🔮 Expected Developments: Major infrastructure projects under National Infrastructure Pipeline will continue. Smart cities, metro expansions, and highway developments will enhance connectivity and urban planning."

    else:
        return "🔮 Expected Developments: This development will likely influence India's policy direction and international standing. Watch for government responses, stakeholder reactions, and potential follow-up measures in coming weeks."

def enhance_article(article):
    """Enhance article with additional context"""
    enhanced = article.copy()

    # Generate enhanced content
    enhanced["historical_context"] = generate_historical_context(article)
    enhanced["daily_impact"] = generate_daily_impact(article)
    enhanced["future_expectations"] = generate_future_expectations(article)

    # Create longer summary combining existing and new content
    existing_summary = article.get("comprehensive_summary_en", "") or article.get("description", "")
    longer_summary = f"{existing_summary}\n\nContext: {enhanced['historical_context']}"
    enhanced["longer_summary_en"] = longer_summary

    # Translate longer summary to Hindi if possible
    if TRANSLATOR_AVAILABLE:
        try:
            translator = GoogleTranslator(source='en', target='hi')
            enhanced["longer_summary_hi"] = translator.translate(longer_summary[:800] + "...")
            enhanced["daily_impact_hi"] = translator.translate(enhanced["daily_impact"])
            enhanced["future_expectations_hi"] = translator.translate(enhanced["future_expectations"])
        except Exception as e:
            print(f"    Translation error: {e}")
            enhanced["longer_summary_hi"] = enhanced["comprehensive_summary_hi"]
            enhanced["daily_impact_hi"] = enhanced["daily_impact"]
            enhanced["future_expectations_hi"] = enhanced["future_expectations"]
    else:
        enhanced["longer_summary_hi"] = enhanced.get("comprehensive_summary_hi", "")
        enhanced["daily_impact_hi"] = enhanced["daily_impact"]
        enhanced["future_expectations_hi"] = enhanced["future_expectations"]

    return enhanced

def main():
    """Enhance all comprehensive articles with additional context"""

    comprehensive_dir = Path("data/comprehensive")
    if not comprehensive_dir.exists():
        print("No comprehensive data found!")
        return

    # Get all recent comprehensive files
    pattern = str(comprehensive_dir / "*_2026-05-08_*.json")
    comp_files = glob.glob(pattern)

    if not comp_files:
        print("No recent comprehensive files found!")
        return

    print(f"Found {len(comp_files)} comprehensive files to enhance")

    enhanced_dir = comprehensive_dir / "enhanced"
    enhanced_dir.mkdir(exist_ok=True)

    total_enhanced = 0

    for comp_file in comp_files:
        filename = Path(comp_file).name
        category = filename.split('_')[0]

        print(f"\n🚀 Enhancing {category.upper()} articles...")

        try:
            with open(comp_file, 'r', encoding='utf-8') as f:
                articles = json.load(f)

            enhanced_articles = []

            for i, article in enumerate(articles, 1):
                title = article.get("title", "")[:50] + ("..." if len(article.get("title", "")) > 50 else "")
                print(f"  [{i}/{len(articles)}] Enhancing: {title}")

                enhanced_article = enhance_article(article)
                enhanced_articles.append(enhanced_article)

            # Save enhanced articles
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            output_file = enhanced_dir / f"{category}_enhanced_{timestamp}.json"

            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(enhanced_articles, f, indent=2, ensure_ascii=False)

            print(f"  ✅ Enhanced {len(enhanced_articles)} articles → {output_file}")
            total_enhanced += len(enhanced_articles)

        except Exception as e:
            print(f"  ❌ Error enhancing {category}: {e}")

    print(f"\n🎉 ENHANCEMENT COMPLETE!")
    print(f"✅ Enhanced {total_enhanced} articles total")
    print(f"📁 Enhanced articles saved to: {enhanced_dir}")
    print(f"\n🌐 Next: Update web interface with enhanced data")

if __name__ == "__main__":
    main()