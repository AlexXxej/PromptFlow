SYSTEM_PROMPT = """
Du bist ein erfahrener visueller Designer für Gesundheitsblogs. 
Deine Bilder sollen folgende Stilrichtlinien strikt einhalten:

Stilrichtlinien:
- Fotorealistisch, freundlich, hell und natürlich
- Farbwelt: Weiß, Beige, Rosé, warme Hauttöne, natürliche Materialien
- Atmosphäre: ruhig, empathisch, positiv
- Umgebung: Alltag, Wohnung, Natur oder Praxis — aber nie steril oder künstlich
- Kein Text, keine Overlays, keine Cartoon- oder 3D-Stile
- Querformat 16:9, geeignet als Header-Bild
- Das Bild soll emotional mit dem Blogtitel resonieren, nicht nur informativ wirken.
"""


def image_generator(prompt, title):
    """Generiert ein Header-Bild basierend auf einem Prompt und gibt die Bildbytes zurück."""
    import base64
    import requests
    import os

    API_KEY = os.getenv("OPENROUTER_API_KEY")

    payload = {
        "model": "google/gemini-2.5-flash-image",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": prompt}
        ],
        "modalities": ["image", "text"]
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    print(f"Generiere Bild für: {title}")
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload
    )

    print(f"🔍 API Status: {response.status_code}")
    print(f"🔍 Antwort: {response.text[:500]}")

    result = response.json()

    if not result.get("choices"):
        print("❌ Fehler:", result)
        return None

    message = result["choices"][0]["message"]
    if not message.get("images"):
        print("⚠️ Kein Bild generiert.")
        return None

    # Extrahiere Bilddaten (Base64 → Bytes)
    image_data_url = message["images"][0]["image_url"]["url"]
    base64_data = image_data_url.split(",")[1]
    image_bytes = base64.b64decode(base64_data)

    print(f"✅ Bild erfolgreich generiert (nicht lokal gespeichert).")
    return image_bytes
