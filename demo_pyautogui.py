import pyautogui
import webbrowser
import time

from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os
import re

SCOPES = ['https://www.googleapis.com/auth/contacts']

def authenticate_google():
    creds = None
    # Load token if exists
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    # If no creds, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=8080)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    return creds

def save_contacts(phone_numbers):
    creds = authenticate_google()
    service = build('people', 'v1', credentials=creds)

    for idx, number in enumerate(phone_numbers, start=1):
        contact_name = f"A{idx}"

        new_contact = {
            "names": [{"givenName": contact_name}],
            "phoneNumbers": [{"value": number}]
        }

        service.people().createContact(body=new_contact).execute()
        print(f"✅ Saved {contact_name}: {number}")

def delete_contacts_by_numbers(numbers):
    creds = authenticate_google()
    service = build('people', 'v1', credentials=creds)
    for number in numbers:
        # Search for the contact by phone number
        results = service.people().searchContacts(
            query=number,
            readMask="names,phoneNumbers"
        ).execute()

        if "results" not in results or not results["results"]:
            print(f"❌ No contact found for {number}")
            continue

        for contact in results["results"]:
            resource_name = contact["person"]["resourceName"]
            display_name = contact["person"].get("names", [{}])[0].get("displayName", "Unknown")

            # Delete the contact
            service.people().deleteContact(resourceName=resource_name).execute()
            print(f"🗑️ Deleted {display_name}: {number}")


webbrowser.open('https://web.whatsapp.com/')

time.sleep(15)

phone_number = ['1111111111', '2222222222', '3333333333']

save_contacts(phone_number)


pyautogui.press('tab', presses=4, interval=0.2)
time.sleep(0.3)
pyautogui.write("test", interval=0.2)
time.sleep(0.3)
pyautogui.press('enter')
time.sleep(5)
pyautogui.press('tab', presses=10, interval=0.2)
time.sleep(0.3)
pyautogui.press('enter')
time.sleep(1)
pyautogui.press('tab', presses=4, interval=0.2)
time.sleep(0.3)
pyautogui.press('enter')
time.sleep(3)

for number in phone_number:
    # Type the phone number
    pyautogui.write(number, interval=0.2)
    time.sleep(0.3)
    # Press enter to select the chat
    pyautogui.press('enter')
    time.sleep(2)  # Wait for chat to open

pyautogui.press('tab', presses=6, interval=0.2)
time.sleep(0.3)
pyautogui.press('enter')

pyautogui.press('tab', presses=2, interval=0.2)
time.sleep(0.3)
pyautogui.press('enter')


delete_contacts_by_numbers(phone_number)