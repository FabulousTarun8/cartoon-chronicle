import re
import feedparser
from pipeline.satire_engine import NewsCluster

RSS_FEEDS = {
    "The Hindu": "https://www.thehindu.com/news/national/feeder/default.rss",
    "Indian Express": "https://indianexpress.com/section/india/feed/",
    "LiveMint": "https://www.livemint.com/rss/news",
    "BBC India": "https://feeds.bbci.co.uk/news/world/asia/india/rss.xml",
}

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "after", "over",
    "into", "amid", "says", "said", "will", "have", "has", "are", "was",
    "india", "indian", "new", "govt", "government", "minister", "state"
}


def _keywords(text: str) -> set:
    words = re.findall(r"[a-zA-Z]{4,}", text.lower())
    return {w for w in words if w not in STOPWORDS}


def fetch_top_news_cluster() -> NewsCluster:
    articles = []

    for source_name, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)
        for entry in feed.entries[:8]:
            title = entry.get("title", "").strip()
            summary = re.sub(r"<[^>]+>", "", entry.get("summary", "")).strip()
            link = entry.get("link", "")
            if title:
                articles.append({
                    "source": source_name,
                    "title": title,
                    "summary": summary[:250],
                    "link": link,
                    "keys": _keywords(title),
                })

    if not articles:
        raise RuntimeError("No news fetched. Check your Wi-Fi!")

    best_cluster = None
    best_score = 0

    for i, base in enumerate(articles):
        matches = [base]
        seen_sources = {base["source"]}

        for j, other in enumerate(articles):
            if i == j or other["source"] in seen_sources:
                continue
            if len(base["keys"] & other["keys"]) >= 2:
                matches.append(other)
                seen_sources.add(other["source"])

        if len(matches) > best_score:
            best_score = len(matches)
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
