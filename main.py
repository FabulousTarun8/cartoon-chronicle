import json
import os
from dataclasses import asdict
from pipeline.scraper import fetch_top_news_cluster
from pipeline.satire_engine import generate_cartoon_blueprint


def run_autonomous_edition():
    print("📡 Scraping live news across multiple outlets...")
    cluster = fetch_top_news_cluster()
    print(f"📰 Top Story: {cluster.headline}")
    print(f"🔗 Checked {len(cluster.sources)} source(s)\n")

    print("🧠 Writing unbiased cartoon script...")
    blueprint = generate_cartoon_blueprint(cluster)

    os.makedirs("output", exist_ok=True)
    with open("output/latest_cartoon.json", "w", encoding="utf-8") as f:
        json.dump(asdict(blueprint), f, indent=2, ensure_ascii=False)

    print("\n✅ DONE! Here is your generated cartoon blueprint:\n")
    print(json.dumps(asdict(blueprint), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_autonomous_edition()
