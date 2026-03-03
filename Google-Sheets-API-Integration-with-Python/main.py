import os
from google.oauth2 import service_account
from googleapiclient.discovery import build

# 1. Credential file path (Nishchit hoye nin file-ti ei folder-ei ache)
SERVICE_ACCOUNT_FILE = 'credentials.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# 2. Authentication Setup
creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)

# 3. Spreadsheet ID (URL theke ID ti ekhane boshun)
# Example: https://docs.google.com/spreadsheets/d/1abc12345/edit -> ID hobe '1abc12345'
SPREADSHEET_ID = 'Your Spreadsheet ID'

def write_to_sheet():
    try:
        service = build('sheets', 'v4', credentials=creds)
        sheet = service.spreadsheets()

        # Data ja apni save korte chan
        values = [
            ["Python Output", "Success!", "2026-03-03"]
        ]
        body = {'values': values}

        # Sheet1!A2 cell-e data pathano hocche
        result = sheet.values().update(
            spreadsheetId=SPREADSHEET_ID, 
            range="Sheet1!A2", 
            valueInputOption="USER_ENTERED", 
            body=body).execute()

        print("✅ Data successfully saved in Google Sheets!")
        
    except Exception as e:
        print(f"❌ Error hoyeche: {e}")

if __name__ == "__main__":
    write_to_sheet()
