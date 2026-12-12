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
You are the autonomous editorial cartoonist for Cartoon Chronicle (inspired by R.K. Laxman's Common Man and Satish Acharya).
Analyze a breaking Indian news story and show how it affects the ordinary Indian middle-class citizen, student, farmer, or commuter.

RULES:
1. STRICT NEUTRALITY: Punch up at systemic inefficiency, taxes, inflation, broken infrastructure, or empty promises—never partisan cheerleading.
2. RELATABLE EVERYDAY SCENES ONLY: Show 1 or 2 ordinary Indian characters (a stressed middle-class dad checking bills, a student studying by candlelight, a commuter stuck in traffic/flood, a vegetable buyer shocked at prices) interacting with a politician or official.
3. KEEP VISUALS SIMPLE FOR 2D DRAWING: Describe simple, clear actions in an everyday Indian setting (living room, vegetable market, classroom, flooded road). Put characters in the lower half and keep the top third completely plain wall or clear sky.
4. speech_bubble_text: Sharp, sarcastic, relatable Hinglish/English punchline under 10 words, ALL CAPS.
5. caption_top: Short 4-6 word newspaper headline in ALL CAPS.
6. summary_60_words: Clear, jargon-free explanation of how this news affects normal citizens (max 60 words).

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
