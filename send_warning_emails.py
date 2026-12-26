import os
import base64
import pandas as pd

from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Gmail permission
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


def gmail_service():

    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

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

    return {"raw": raw_message}


# ==========================================
# LOAD LOW ATTENDANCE DATA
# ==========================================

df = pd.read_csv("data/low_attendance.csv")


if df.empty:

    print("No student has attendance below 75%.")

else:

    # ==========================================
    # LOAD EMAIL LOG
    # ==========================================

    log_file = "data/email_log.csv"

    if os.path.exists(log_file):

        email_log = pd.read_csv(log_file)

    else:

        email_log = pd.DataFrame(
            columns=[
                "Reg No",
                "Name",
                "Attendance",
                "Email",
                "Status"
            ]
        )


    # ==========================================
    # CREATE GMAIL SERVICE
    # ==========================================

    service = gmail_service()

    sender = "rishavhp190623@gmail.com"


    print("\n===== EMAIL PROCESS =====\n")


    # ==========================================
    # PROCESS EACH STUDENT
    # ==========================================

    for _, student in df.iterrows():

        reg_no = student["Reg No"]
        name = student["Name"]
        attendance = student["Attendance"]
        receiver = student["Email"]


        # Check if email was already sent
        already_sent = (
            (email_log["Reg No"].astype(str) == str(reg_no))
            & (email_log["Status"] == "Sent")
        ).any()


        if already_sent:

            print(f"SKIPPED: {name}")
            print("Reason: Warning email already sent.\n")

            continue


        # ==========================================
        # CREATE EMAIL
        # ==========================================

        subject = "Attendance Warning - Attendance Below 75%"


        body = f"""
Dear {name},

This is an official attendance warning.

Your current attendance is {attendance}%, which is below the required 75% attendance.

Please attend classes regularly and improve your attendance.

Regards,
Attendance Monitoring System
Purnea College of Engineering
"""


        message = create_message(
            sender,
            receiver,
            subject,
            body
        )


        # ==========================================
        # SEND EMAIL
        # ==========================================

        try:

            sent = service.users().messages().send(
                userId="me",
                body=message
            ).execute()


            print(f"EMAIL SENT: {name} ({receiver})")


            # Add successful email to log
            new_record = pd.DataFrame([{
                "Reg No": reg_no,
                "Name": name,
                "Attendance": attendance,
                "Email": receiver,
                "Status": "Sent"
            }])


            email_log = pd.concat(
                [email_log, new_record],
                ignore_index=True
            )


            # Save log immediately
            email_log.to_csv(
                log_file,
                index=False
            )


        except Exception as e:

            print(f"FAILED: {name}")
            print("Error:", e)


    print("\n===== EMAIL PROCESS COMPLETED =====")