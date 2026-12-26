import os
import base64

from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Permission required for sending email
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


def gmail_service():

    creds = None

    # Check if login token already exists
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    # If login is not available, ask Google for authorization
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        # Save login information
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build(
        "gmail",
        "v1",
        credentials=creds
    )


def create_message(sender, receiver, subject, body):

    message = MIMEText(body)

    message["To"] = receiver
    message["From"] = sender
    message["Subject"] = subject

    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    return {
        "raw": raw_message
    }


# Create Gmail service
service = gmail_service()

# Your Gmail address
sender = "rishavhp190623@gmail.com"
receiver = "rishavhp190623@gmail.com"

message = create_message(
    sender,
    receiver,
    "Attendance Monitoring System - Test",
    "Hello!\n\n"
    "This is a test email from the "
    "AI-Based Student Attendance Monitoring System.\n\n"
    "Gmail API is working successfully."
)

# Send email
sent_message = service.users().messages().send(
    userId="me",
    body=message
).execute()

print("\n================================")
print("TEST EMAIL SENT SUCCESSFULLY!")
print("================================")
print("Message ID:", sent_message["id"])
print("Sent To:", receiver)