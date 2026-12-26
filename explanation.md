# Automatic Attendance Warning Email Sender

## 1. Project Overview

The Automatic Attendance Warning Email Sender is a Python-based project that converts attendance information from a PDF, combines it with a student email database, identifies students with attendance below 75%, and sends them warning emails through the Gmail API.

The system also prevents the same warning email from being sent repeatedly. Sent emails are recorded in a CSV log.

The project is suitable for a college or classroom environment, but it is currently configured for the data and Gmail account used in this workspace. It may need to be modified before use in a real institution.

## 2. Problem the Project Solves

Manually checking attendance records and notifying low-attendance students is time-consuming and prone to errors. This project automates the process by:

1. Reading attendance data from a PDF.
2. Converting that data into a structured CSV file.
3. Matching each student with an email address.
4. Finding students below the 75% attendance requirement.
5. Sending a personalized attendance warning email.
6. Recording successful sends to avoid duplicate emails.

## 3. Main Objective

The objective of the project is to create an automated attendance-monitoring workflow that:

- Processes student attendance records.
- Filters students whose attendance is less than 75%.
- Sends a clear and personalized warning email.
- Keeps a record of all successfully sent warnings.
- Provides a test script for verifying Gmail API integration.

## 4. Complete Project Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Place attendance PDF in data/attendance.pdf]
    B --> C[pdf_extractor.py]
    C --> D[Extract PDF tables]
    D --> E[Convert attendance values to numbers]
    E --> F[Save data/attendance.csv]

    F --> G[merge_data.py]
    H[Load data/students.csv] --> G
    G --> I[Merge by Reg No]
    I --> J[Save data/final_data.csv]

    J --> K[attendance_checker.py]
    K --> L{Attendance below 75 percent?}
    L -- Yes --> M[Save student in data/low_attendance.csv]
    L -- No --> N[Exclude student]

    M --> O[send_warning_emails.py]
    O --> P[Load low attendance CSV]
    P --> Q[Load data/email_log.csv]
    Q --> R[Authenticate with Gmail API]

    R --> S{Was a Sent record already found for Reg No?}
    S -- Yes --> T[Skip the student]
    S -- No --> U[Create personalized warning email]
    U --> V{Gmail API send successful?}
    V -- Yes --> W[Add Sent record to email log]
    V -- No --> X[Print the failure message]
    W --> Y[Save data/email_log.csv]
    X --> Z([End process])
    T --> Z
    Y --> Z
    N --> Z
```

## 5. Source Files

### 5.1 `pdf_extractor.py`

This script reads the PDF file at `data/attendance.pdf`.

Its functions are:

- Opens the PDF using `pdfplumber`.
- Goes through every page.
- Extracts the first table found on each page.
- Skips the table header row.
- Adds extracted rows to a list.
- Creates a pandas DataFrame with these columns:
  - `S No`
  - `Reg No`
  - `Name`
  - `Roll No`
  - `Attendance`
- Converts attendance values into numeric values.
- Replaces values that cannot be converted with `NaN`.
- Saves the result as `data/attendance.csv`.

The PDF extraction depends on the PDF containing a recognizable table. If the PDF layout is scanned as an image or uses a format that cannot be detected as a table, extraction may fail or produce incorrect data.

### 5.2 `merge_data.py`

This script combines attendance data with student email data.

It loads:

- `data/attendance.csv`
- `data/students.csv`

It merges the records using the `Reg No` column. The merge is a left merge, so every attendance record is retained. The student email file is reduced to the `Reg No` and `Email` columns before merging.

The output is:

- Printed to the terminal.
- Saved as `data/final_data.csv`.

The script also checks for missing email addresses and displays the registration number, name, and attendance of any student who could not be matched.

### 5.3 `attendance_checker.py`

This script reads `data/final_data.csv` and searches for rows where:

```text
Attendance < 75
```

A student with exactly 75% attendance is not considered below the threshold. Students who meet or exceed 75% are excluded from the warning list.

Low-attendance records are saved as `data/low_attendance.csv`.

### 5.4 `send_warning_emails.py`

This is the main Gmail automation script.

It performs the following tasks:

1. Loads `data/low_attendance.csv`.
2. Loads or creates `data/email_log.csv`.
3. Authenticates with the Gmail API.
4. Creates a personalized email for each student.
5. Checks whether the same registration number already has a log entry with status `Sent`.
6. Skips already notified students.
7. Sends a warning email to students who have not yet been notified.
8. Adds successful sends to the log and saves it immediately.

The warning email contains:

- The student's name.
- The student's current attendance percentage.
- A warning that attendance is below 75%.
- A request to attend classes regularly.
- The sender system name and Purnea College of Engineering.

The sender address is currently hard-coded in the script. It must be replaced with the authorized Gmail account for deployment.

### 5.5 `test_email.py`

This script verifies that Gmail authentication and sending are working.

It:

- Loads or creates the OAuth token.
- Creates a Gmail API service.
- Sends a test message.
- Prints the Gmail message ID if sending succeeds.

This should be run before `send_warning_emails.py` for initial setup and troubleshooting.

## 6. Data Files

### `data/attendance.pdf`

The source PDF containing attendance records.

### `data/attendance.csv`

Created by `pdf_extractor.py`. It contains extracted attendance records.

### `data/students.csv`

Contains registration numbers, names, and email addresses. This file is manually maintained.

### `data/final_data.csv`

Created by `merge_data.py`. It combines attendance records with student email addresses.

### `data/low_attendance.csv`

Created by `attendance_checker.py`. It contains only students with attendance below 75%.

### `data/email_log.csv`

Stores successful email activity with these columns:

- `Reg No`
- `Name`
- `Attendance`
- `Email`
- `Status`

The status used for a successful send is `Sent`.

## 7. Gmail Authentication

The project uses Google OAuth 2.0.

### `credentials.json`

This file contains the Google OAuth client configuration downloaded from Google Cloud Console. It is required for the first authentication.

### `token.json`

This file stores the authorized login credentials. It is created after successful authorization.

Authentication behavior:

- If `token.json` exists, the script loads it.
- If the token is invalid or expired and contains a refresh token, the script refreshes it.
- Otherwise, the script opens Google's browser-based authorization page.
- A successfully created token is saved to `token.json`.

Both `credentials.json` and `token.json` are sensitive authentication files. They must not be shared or uploaded to public repositories.

## 8. Required Python Libraries

The project uses:

- `pandas`
- `pdfplumber`
- `google-auth`
- `google-auth-oauthlib`
- `google-api-python-client`

Install the dependencies with:

```powershell
pip install pandas pdfplumber google-auth google-auth-oauthlib google-api-python-client
```

## 9. Google Cloud Setup

Before running the email scripts:

1. Create or select a project in Google Cloud Console.
2. Enable the Gmail API.
3. Configure the OAuth consent screen.
4. Add the Gmail account that will send messages as a test user, if the app is in testing mode.
5. Create OAuth client credentials for a desktop application.
6. Download the credentials file and save it in the project directory as `credentials.json`.
7. Run `test_email.py`.
8. Complete the browser-based Google login and grant Gmail sending permission.

The scripts request:

```text
https://www.googleapis.com/auth/gmail.send
```

This permission allows sending email but should not be confused with full Gmail account access.

## 10. How to Run the Project

Run the scripts in this order from the project directory:

```powershell
python pdf_extractor.py
python merge_data.py
python attendance_checker.py
python test_email.py
python send_warning_emails.py
```

The steps should be understood as:

1. Extract attendance from the PDF.
2. Merge attendance with student emails.
3. Find low-attendance students.
4. Test Gmail API authentication and email sending.
5. Send warning emails.

In normal daily use, the data extraction and filtering scripts can be run before the email script.

## 11. Duplicate-Sending Prevention

Before sending an email, `send_warning_emails.py` checks `data/email_log.csv` for a record where:

- The registration number matches.
- The status is `Sent`.

If a matching record exists, the student is skipped.

This prevents repeated warnings as long as the log is maintained and the registration number values remain consistent.

If the log is deleted or modified, the duplicate check may not recognize that a warning was already sent.

## 12. Example Scenario

Suppose a student's attendance record is:

```text
Reg No: 23151131013
Name: Pintu Kumar
Attendance: 72%
Email: PintuKumar@gmail.com
```

The process is:

1. `pdf_extractor.py` extracts the record from the PDF.
2. `merge_data.py` finds and attaches `PintuKumar@gmail.com`.
3. `attendance_checker.py` sees that 72 is less than 75.
4. The student is added to `data/low_attendance.csv`.
5. `send_warning_emails.py` checks the email log.
6. If no successful sent record exists, the script sends a personalized warning email.
7. The sender and receiver details are saved in `data/email_log.csv`.

## 13. Strengths of the Project

- Automates multiple steps that would otherwise be done manually.
- Uses pandas for structured data processing.
- Separates PDF extraction, data merging, filtering, and email sending.
- Uses Gmail OAuth instead of storing a Gmail password.
- Supports an email-send log.
- Prevents duplicate sends for successfully logged emails.
- Includes a dedicated test script.
- Produces intermediate CSV files that can be inspected and corrected.

## 14. Limitations

The current project has several limitations:

- PDF extraction assumes that attendance data exists in identifiable table rows.
- Matching depends on exact `Reg No` values.
- Missing or malformed registration numbers can prevent a match.
- The email address list must be manually maintained.
- The recipient addresses in the current CSV appear to be placeholder or generated addresses.
- The sender address is hard-coded.
- The script sends one email at a time.
- Duplicate protection is based on a local CSV, not a database.
- Failed sends are printed as errors but are not added to `email_log.csv`.
- The project does not automatically run on a schedule.
- It does not verify whether an email address exists before sending.
- There is no graphical user interface.
- Gmail API limits and OAuth testing restrictions apply.

## 15. Possible Improvements

The project could be improved with:

- A configuration file for the sender address, attendance threshold, and file paths.
- A requirements or dependency lock file.
- Scheduled execution using Windows Task Scheduler.
- A database instead of CSV-based email logging.
- A status of `Failed` in the email log.
- Retry and error handling for temporary Gmail API failures.
- Email address validation.
- Better PDF extraction for multiple layouts.
- A dry-run mode that only shows which emails would be sent.
- Unit tests for merging and attendance filtering.
- A simple web or desktop interface.
- Environment variables or a secure configuration system for credentials.
- An institution-approved email domain and real student email addresses.

## 16. Conclusion

This project demonstrates an end-to-end automation pipeline:

```text
PDF -> CSV -> Merge Student Details -> Filter Low Attendance
     -> Authenticate Gmail -> Send Warning Emails -> Save Log
```

It combines PDF processing, pandas data analysis, and Google Gmail API integration. The modular scripts make the process easy to explain and test, while the CSV files provide clear evidence of the system's intermediate and final results.
