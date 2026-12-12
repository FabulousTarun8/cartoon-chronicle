# 🗞️ Cartoon Chronicle

## 🎨 Live Output Example
![Sample Cartoon](assets/sample_cartoon.png)

> **Zero human editors. Zero political bias. 100% autonomous editorial cartoons + 60-word news.**


**Cartoon Chronicle** is an open-source, self-running news platform that scrapes breaking stories in real time, cross-checks facts across opposing media outlets, distills the core hypocrisy or irony, and generates newspaper-style satirical cartoons paired with crisp, jargon-free summaries.

---

## ⚡ Why Cartoon Chronicle?

Traditional news apps either drown you in walls of text or feed you partisan spin. **Cartoon Chronicle** removes humans from the editorial loop entirely:

- **🤖 100% Autonomous Pipeline:** Scrapes, fact-checks, writes satire, illustrates, and publishes without human intervention.
- **⚖️ Radical Non-Partisanship:** Evaluates every story through a multi-source consensus engine—punching up at power, bureaucracy, and hypocrisy regardless of party or ideology.
- **🎨 Editorial Ink-and-Wash Style:** Generates classic newspaper-style visual metaphors (visual juxtaposition, everyday analogies, and sharp one-liners) instead of generic AI art.
- **📖 Instant Clarity:** Understand the whole story in 3 seconds from the cartoon, or scroll for a plain-English 60-word breakdown.
- **🔍 Open Audit Trail:** Every post exposes the raw source links and AI reasoning trace used to generate the cartoon.

---

## 🧠 How the Autonomous Pipeline Works

```text
[ Multi-Source RSS / News Scraper ]
               │
               ▼
[ Fact & Irony Extractor (LLM) ] ──► Strips bias; extracts Claim vs. Reality
               │
               ▼
[ Satire Metaphor Architect ]    ──► Picks visual trope + writes <10-word bubble
               │
               ▼
[ Ink-and-Wash Scene Generator ] ──► Generates illustration + crisp comic typography
               │
               ▼
[ Auto-Publisher & Audit Logger ] ──► Pushes Cartoon + 60-Word Summary to Feed
```

---

## 🚀 Quickstart (Run Locally)

### 1. Clone the repository
```bash
git clone [https://github.com/FabulousTarun8/cartoon-chronicle.git](https://github.com/FabulousTarun8/cartoon-chronicle.git)
cd cartoon-chronicle
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
```bash
cp .env.example .env
# Add your LLM API key and Image Generation API key inside .env
```

### 4. Run the Satire Engine demo
```bash
python pipeline/satire_engine.py
```

---

## 🗺️ Open-Source Roadmap

- [x] Core Satire Metaphor & Fact-Distillation Engine (`pipeline/satire_engine.py`)
- [ ] Multi-source RSS & wire-feed aggregator with topic clustering
- [ ] Automated speech-bubble bounding box & comic typography renderer
- [ ] Minimalist swipeable web & mobile feed UI (white canvas, yellow/green accents, bold typography)
- [ ] "Tap for Receipts" interactive source pins inside cartoons
- [ ] Multi-language vernacular bubble translation (Hindi, Tamil, Marathi, Bengali)

---

## 🤝 Contributing

We are building this in the open! Whether you're into **LLM prompt engineering, web scraping, computer vision, frontend UI, or political satire**, check out [CONTRIBUTING.md](CONTRIBUTING.md) to grab an issue and submit a PR.

---

## 📜 License

Released under the **MIT License**. Build freely, fork boldly, keep power accountable.
