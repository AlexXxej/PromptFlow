# google_connector.py

import os
import pickle
import gspread
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

# Zugriffsebenen für Google APIs
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive",
]

def get_google_clients():
    creds = None

    # Gespeicherte Zugangsdaten wiederverwenden
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)

    # falls keine gültigen Credentials vorhanden → neuen Login starten
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
            creds = flow.run_local_server(port=0)

        # neuen Token speichern
        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    # Clients erzeugen
    sheets_client = gspread.authorize(creds)
    drive_client = build("drive", "v3", credentials=creds)

    return sheets_client, drive_client
