# main.py

from agents.prompt_generator import prompt_generator
from agents.image_generator import image_generator
from agents.google_connector import get_google_clients
from googleapiclient.http import MediaIoBaseUpload
from io import BytesIO
import pandas as pd

# Google Sheet Name
SHEET_NAME = "Endo_Health"
WORKSHEET_NAME = "images"

# ID deines Drive-Ordners
FOLDER_ID = "1ob2x1yk6bsDOomaHsT0QUZ2_UgSwTX8o"

def main():
    # Google Clients laden
    sheets_client, drive_client = get_google_clients()
    
    # Sheet öffnen
    sheet = sheets_client.open(SHEET_NAME).worksheet(WORKSHEET_NAME)
    data = sheet.get_all_records()
    df = pd.DataFrame(data)

    for i, row in df.iterrows():
        title = row["title"]
        status = row["status"]

        if status.strip().lower() == "pending":
            print(f"\n Starte Workflow für: {title}")

            # 1️⃣ Prompt generieren
            prompt = prompt_generator(title)
            if not prompt:
                print("Kein Prompt generiert, übersprungen.")
                continue

            print(f"\n Prompt generiert:\n{prompt}\n")

            # 2️⃣ Bild generieren (liefert Bytes statt Datei)
            try:
                image_bytes = image_generator(prompt, title)
                if not image_bytes:
                    print("Kein Bild erhalten – Übersprungen.")
                    continue
                print(" Bild erfolgreich generiert.")
            except Exception as e:
                print(f"Fehler bei der Bildgenerierung: {e}")
                continue

            # 3️⃣ Hochladen zu Google Drive
            print("Lade Bild zu Google Drive hoch.")

            media = MediaIoBaseUpload(BytesIO(image_bytes), mimetype="image/png")
            file_metadata = {
                "name": f"{title}.png",
                "parents": [FOLDER_ID]
            }

            uploaded = drive_client.files().create(
                body=file_metadata, media_body=media, fields="id"
            ).execute()

            image_url = f"https://drive.google.com/uc?id={uploaded['id']}"
            print(f"✅ Hochgeladen zu Drive: {image_url}")

            # 4️⃣ Sheet aktualisieren
            sheet.update_cell(i + 2, df.columns.get_loc("prompt") + 1, prompt)
            sheet.update_cell(i + 2, df.columns.get_loc("image_url") + 1, image_url)
            sheet.update_cell(i + 2, df.columns.get_loc("status") + 1, "done")

            print(f"📝 Status für '{title}' aktualisiert → done")

    print("\n🎯 Workflow abgeschlossen.\n")


if __name__ == "__main__":
    main()
