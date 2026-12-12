import re
import feedparser
from pipeline.satire_engine import NewsCluster

RSS_FEEDS = {
    "The Hindu": "https://www.thehindu.com/news/national/feeder/default.rss",
    "Indian Express": "https://indianexpress.com/section/india/feed/",
    "LiveMint": "https://www.livemint.com/rss/news",
    "NDTV": "https://feeds.feedburner.com/ndtvnews-india-news",
}

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "after", "over",
    "into", "amid", "says", "said", "will", "have", "has", "are", "was",
    "india", "indian", "new", "govt", "government", "minister", "state",
}

# Boost stories that hit everyday Indian citizens
COMMON_MAN_TOPICS = {
    "price", "prices", "inflation", "petrol", "diesel", "tomato", "onion",
    "tax", "taxes", "gst", "exam", "exams", "neet", "paper", "leak", "result",
    "job", "jobs", "unemployment", "layoff", "salary", "train", "railway",
    "traffic", "pothole", "road", "water", "power", "electricity", "bill",
    "pollution", "aqi", "farmer", "farmers", "crop", "msp", "hospital",
    "school", "college", "fee", "fees", "rent", "middle", "class", "scam",
    "delay", "flood", "rain", "heatwave", "bank", "emi", "loan", "corruption",
}

# Push down boring diplomatic summits & VIP protocol headlines
BORING_VIP_WORDS = {
    "summit", "bilateral", "diplomatic", "diaspora", "tour", "delegation",
    "envoy", "mou", "partnership", "talks", "visit", "conclave", "g20", "un",
}


def _keywords(text: str) -> set:
    words = re.findall(r"[a-zA-Z]{3,}", text.lower())
    return {w for w in words if w not in STOPWORDS}


def fetch_top_news_cluster() -> NewsCluster:
    articles = []

    for source_name, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)
        for entry in feed.entries[:12]:
            title = entry.get("title", "").strip()
            summary = re.sub(r"<[^>]+>", "", entry.get("summary", "")).strip()
            link = entry.get("link", "")
            if title:
                articles.append({
                    "source": source_name,
                    "title": title,
                    "summary": summary[:250],
                    "link": link,
                    "keys": _keywords(title + " " + summary),
                })

    if not articles:
        raise RuntimeError("No news fetched. Check your Wi-Fi!")

    best_cluster = None
    best_score = -999

    for i, base in enumerate(articles):
        matches = [base]
        seen_sources = {base["source"]}

        for j, other in enumerate(articles):
            if i == j or other["source"] in seen_sources:
                continue
            if len(base["keys"] & other["keys"]) >= 2:
                matches.append(other)
                seen_sources.add(other["source"])

        common_hits = len(base["keys"] & COMMON_MAN_TOPICS)
        vip_penalty = len(base["keys"] & BORING_VIP_WORDS)
        score = (common_hits * 4) + (len(matches) * 2) - (vip_penalty * 5)

        if score > best_score:
            best_score = score
            best_cluster = matches

    chosen = best_cluster if best_cluster else [articles[0]]

    return NewsCluster(
        headline=chosen[0]["title"],
        sources=[item["link"] for item in chosen],
        raw_snippets=[
            f"[{item['source']}] {item['title']} — {item['summary']}"
            for item in chosen
        ],
    )
