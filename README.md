# Attendance Monitoring System

**Tech Stack:** Python, Pandas, Gmail API

## Overview

The Attendance Monitoring System is a Python-based project that automates student attendance monitoring and email notifications.

It extracts attendance data from PDF files, identifies students whose attendance is below the required 75%, and automatically sends warning emails through the Gmail API.

## Features

- **PDF Data Extraction:** Extracts student attendance details from PDF files.
- **Data Merging:** Combines attendance data from different sources.
- **Attendance Checking:** Identifies students with attendance below 75%.
- **Automatic Email Notifications:** Sends warning emails to students with low attendance using the Gmail API.
- **Email Testing:** Provides a separate script to test email functionality.

## Project Structure

```text
Attendance-Monitoring-System/
│
├── data/
│
├── attendance_checker.py
├── merge_data.py
├── pdf_extractor.py
├── send_warning_emails.py
├── test_email.py
│
├── credentials.json
├── token.json
├── .gitignore
└── README.md
```

**Note:** `credentials.json` and `token.json` are private files and should never be uploaded to GitHub.

## Technologies Used

- Python
- Pandas
- Gmail API
- PDF Data Extraction
- Google OAuth 2.0

## How It Works

1. Upload the student attendance PDF files.
2. Extract attendance information from the PDF files.
3. Merge the extracted attendance data.
4. Check each student's attendance percentage.
5. Identify students whose attendance is below 75%.
6. Send automatic warning emails using the Gmail API.

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/rishavraj0707/attendance_monitoring_system.git
```

**2. Navigate to the project folder**

```bash
cd attendance_monitoring_system
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install required libraries**

Install the Python packages used by the project:

```bash
pip install pandas
```

Also install the PDF extraction and Google API libraries required by your scripts.

**6. Configure Gmail API**

- Create a project in Google Cloud Console.
- Enable the Gmail API.
- Configure OAuth consent and create OAuth client credentials.
- Download the OAuth credentials file.
- Place `credentials.json` in the project root.
- Run the email functionality to complete Google authentication and generate `token.json`.

Google Cloud Console: https://console.cloud.google.com/

## Usage

Run the Python scripts according to the workflow:

```bash
python pdf_extractor.py
python merge_data.py
python attendance_checker.py
python send_warning_emails.py
```

To test email functionality:

```bash
python test_email.py
```

## Attendance Criteria

The system uses a minimum attendance requirement of **75%**.

- Attendance below 75%: Student is identified for a warning email.
- Attendance of 75% or above: No low-attendance warning is required.

## Security

- Never upload `credentials.json` to GitHub.
- Never upload `token.json` to GitHub.
- Keep student personal information and attendance records private.
- Add sensitive files and folders to `.gitignore`.

## Future Improvements

- Develop a web-based dashboard for attendance monitoring.
- Generate automated attendance reports.
- Support multiple attendance criteria.
- Add an interface to manage student records.

## Author

**Rishav Raj**

B.Tech – Computer Science and Engineering (Artificial Intelligence)

GitHub: https://github.com/rishavraj0707

---

*An automated solution for simplifying student attendance monitoring and low-attendance notifications.*
