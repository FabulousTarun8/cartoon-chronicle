import json
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class NewsCluster:
    headline: str
    sources: List[str]
    raw_snippets: List[str]


@dataclass
class CartoonBlueprint:
    headline: str
    summary_60_words: str
    satire_trope: str
    visual_scene_prompt: str
    speech_bubble_text: str
    caption_top: str
    bias_audit_notes: str
    source_urls: List[str]


SATIRE_SYSTEM_PROMPT = """
You are the autonomous editorial cartoonist for Cartoon Chronicle.
Your job is to analyze a news event from multiple viewpoints, strip away media spin,
and design a sharp, unbiased, hand-drawn newspaper editorial cartoon.

RULES:
1. STRICT NEUTRALITY: Criticize hypocrisy, inefficiency, or broken promises regardless of political party or ideology.
2. VISUAL TROPES (Choose the strongest one):
   - MACRO_DISTRACTION: Loud media/political noise hiding an ignored real-world crisis.
   - LITERAL_IRONY: Contrasting a proud headline/statistic with chaotic ground reality.
   - DOMESTIC_ANALOGY: Shrinking a national policy down to an everyday family/school/office scene.
3. STYLE DIRECTIVE: Hand-inked editorial cartoon illustration, expressive caricatures,
   muted watercolor wash, clean white/off-white background, newspaper comic style.
   Leave speech bubbles blank for programmatic typography overlay.
4. Keep speech_bubble_text under 12 words, punchy, and uppercase.
5. Write summary_60_words in simple, clear, jargon-free English (max 60 words).

Return ONLY valid JSON matching CartoonBlueprint.
"""


def build_satire_prompt(cluster: NewsCluster) -> str:
    """Formats multi-source news snippets into a neutral satire generation prompt."""
    combined_snippets = "\n".join(
        [f"- Source {i+1}: {text}" for i, text in enumerate(cluster.raw_snippets)]
    )
    return (
        f"{SATIRE_SYSTEM_PROMPT}\n\n"
        f"EVENT HEADLINE: {cluster.headline}\n"
        f"MULTI-SOURCE FACTS:\n{combined_snippets}\n"
    )


def mock_generate_blueprint(cluster: NewsCluster) -> CartoonBlueprint:
    """
    Placeholder runner demonstrating the exact output schema.
    Replace this body with your preferred LLM API call (Gemini, OpenAI, or local Ollama).
    """
    return CartoonBlueprint(
        headline=cluster.headline,
        summary_60_words=(
            "Authorities unveiled a record-breaking infrastructure budget today, promising "
            "world-class urban transit within five years. Meanwhile, daily commuters across "
            "major cities faced severe waterlogging and pothole delays following the season's "
            "first heavy downpour, raising questions about maintenance accountability."
        ),
        satire_trope="LITERAL_IRONY",
        visual_scene_prompt=(
            "Editorial newspaper cartoon, hand-drawn black ink outlines with light watercolor wash. "
            "A politician in a crisp white kurta cuts a ribbon on a shiny futuristic miniature model "
            "monorail floating inside a tiny inflatable raft, while floating chest-deep in a flooded, "
            "pothole-filled city street next to a submerged auto-rickshaw. Expressive faces, clean white background, "
            "one empty white speech bubble above the politician."
        ),
        speech_bubble_text="BEHOLD! OUR NEW WORLD-CLASS WATERWAYS!",
        caption_top="INFRASTRUCTURE BUDGET HITS ALL-TIME HIGH",
        bias_audit_notes="Contrasts official budget announcement directly against verified civic flooding reports without partisan targeting.",
        source_urls=cluster.sources,
    )


if __name__ == "__main__":
    sample_news = NewsCluster(
        headline="Record Urban Infrastructure Budget Announced Amid Monsoon Waterlogging",
        sources=[
            "https://example.com/wire-report-budget",
            "https://example.com/city-commuter-delays",
        ],
        raw_snippets=[
            "Ministry announces 35% jump in urban transit and smart-city allocations.",
            "Major arterial roads flooded for 6 hours after 40mm rainfall; commuters stranded.",
        ],
    )

    blueprint = mock_generate_blueprint(sample_news)
    print(json.dumps(asdict(blueprint), indent=2))
