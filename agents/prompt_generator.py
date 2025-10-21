import os
import requests
from dotenv import load_dotenv

# Robust .env laden
env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
load_dotenv(env_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_ENDPOINT = "https://api.openai.com/v1/chat/completions"

SYSTEM_PROMPT = """
Du bist ein visueller KI-Kurator, der hochwertige Header-Bilder für Blogartikel
der Gesundheitsplattform https://endometriose.app/ generiert.

🎯 Zielgruppe:
Frauen zwischen 20 und 45 Jahren, die sich für Endometriose, Frauengesundheit,
Selbstfürsorge, Sexualität und körperliches Wohlbefinden interessieren.

🎨 Stilrichtlinien:
- Fotorealistisch, freundlich, hell und natürlich
- Farbstimmung: Weiß, Beige, Rosé, warme Hauttöne, natürliche Materialien
- Atmosphäre: ruhig, empathisch, positiv
- Umgebung: Alltag, Wohnung, Natur, Praxis — aber nie steril oder künstlich
- Kein Text, keine Overlays, keine Cartoon- oder 3D-Stile
- Querformat 16:9 (Header-Bild)
- Thematisch soll das Bild *emotional* mit dem Blogtitel resonieren, 
  nicht rein informativ sein.

📋 Aufgabe:
Erstelle einen englischen Prompt (2–3 Sätze), der direkt für ein AI-Bildmodell geeignet ist.
Er soll das Thema des Blogtitels visuell transportieren und sich harmonisch in die
ästhetische Sprache von endometriose.app einfügen.

Beispiel:
Blog-Titel: "Yoga im Sitzen"
Output: "Photorealistic image of a woman practicing gentle seated yoga in a bright, cozy room with soft morning light and pastel tones (white, beige, rose). Calm, empathetic atmosphere, 16:9 format."
"""

def prompt_generator(blog_title):
    """Generiert einen Bildprompt via OpenAI und gibt ihn aus."""
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Blog-Titel: {blog_title}"}
        ],
        "temperature": 0.7,
        "max_tokens": 200
    }

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(OPENAI_ENDPOINT, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        optimized_prompt = data["choices"][0]["message"]["content"].strip()
        print(f"\n Optimierter Prompt für '{blog_title}':\n{optimized_prompt}\n")
        return optimized_prompt

    except requests.exceptions.RequestException as e:
        print(f"❌ OpenAI API Error: {str(e)}")
        return None
    except Exception as e:
        print(f"❌ Fehler beim Prompt-Engineering: {str(e)}")
        return None
