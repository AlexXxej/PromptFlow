# Endo Health

## 1. Aufbau des Miniprojekts
- **Google Sheet** (`date`, `title`, `prompt`, `image_url`, `status`) → steuert Workflow  
- **Google Drive** („Endo_Health_Images“) → speichert Bilder  
- **VS Code Struktur:**

```
PromptFlow/
│
├─ agents/
│  ├─ prompt_generator.py
│  ├─ image_generator.py
│  └─ google_connector.py
│
├─ main.py
├─ .env
├─ client_secret.json
└─ token.pickle
```

---

## 2. Workflow
1. **Google Sheet prüfen:** Zeilen mit `status = pending` werden verarbeitet.  
2. **PromptGenerator:** sendet den `title` mit Unternehmenskontext an OpenAI → erstellt Bildprompt.  
3. **ImageGenerator:** nutzt den Prompt für die Bildgenerierung über Google/Banana.  
4. **Upload:** Bild wird im Drive-Ordner *Endo_Health_Images* gespeichert.  
5. **Update:** Sheet erhält `prompt`, `image_url` und `status = done`.

---

## 3. Ausblick
- **Feedback-Loop für AI-Optimierung:**  
  Bewertungen der Prompts und Bilder fließen zurück, um die Generierung schrittweise zu verbessern.  
- **Automatisierte Evaluation:**  
  KI-gestützte Analyse von Bildqualität und thematischer Passung ersetzt manuelle Bewertung.  
- **Integration in Content-Workflows:**  
  Verbindung mit CMS- oder Social-Media-Systemen zur direkten Veröffentlichung.
