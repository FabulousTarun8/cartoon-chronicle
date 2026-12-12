import json
import os
from dataclasses import dataclass
from typing import List
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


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
Analyze a breaking news event from multiple viewpoints, strip away media spin,
and design a sharp, unbiased, hand-drawn newspaper editorial cartoon.

RULES:
1. STRICT NEUTRALITY: Criticize hypocrisy, inefficiency, or broken promises regardless of political party or ideology.
2. VISUAL TROPES (Pick the strongest):
   - MACRO_DISTRACTION: Loud media/political noise hiding an ignored real-world crisis.
   - LITERAL_IRONY: Contrasting a proud headline/statistic with chaotic ground reality.
   - DOMESTIC_ANALOGY: Shrinking a national policy down to an everyday family/school/office scene.
3. STYLE DIRECTIVE: Hand-inked newspaper editorial cartoon, expressive caricatures,
   light watercolor wash, clean white background. Leave one empty white speech bubble.
4. speech_bubble_text: Under 12 words, punchy, ALL CAPS.
5. summary_60_words: Simple, clear, jargon-free English (strictly max 60 words).

Return ONLY valid JSON with keys:
headline, summary_60_words, satire_trope, visual_scene_prompt, speech_bubble_text, caption_top, bias_audit_notes.
"""


def generate_cartoon_blueprint(cluster: NewsCluster) -> CartoonBlueprint:
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        raise ValueError("Missing LLM_API_KEY in your .env file!")

    client = genai.Client(api_key=api_key)

    combined_snippets = "\n".join([f"- {text}" for text in cluster.raw_snippets])
    user_prompt = (
        f"EVENT HEADLINE: {cluster.headline}\n"
        f"MULTI-SOURCE COVERAGE:\n{combined_snippets}\n"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=SATIRE_SYSTEM_PROMPT,
            response_mime_type="application/json",
            temperature=0.7,
        ),
    )

    data = json.loads(response.text)

    return CartoonBlueprint(
        headline=data.get("headline", cluster.headline),
        summary_60_words=data["summary_60_words"],
        satire_trope=data["satire_trope"],
        visual_scene_prompt=data["visual_scene_prompt"],
        speech_bubble_text=data["speech_bubble_text"],
        caption_top=data["caption_top"],
        bias_audit_notes=data["bias_audit_notes"],
        source_urls=cluster.sources,
    )
