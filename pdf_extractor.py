import pdfplumber
import pandas as pd


# PDF file path
pdf_path = "data/attendance.pdf"

# Store all extracted rows
all_rows = []

# Open PDF
with pdfplumber.open(pdf_path) as pdf:

    for page in pdf.pages:

        # Extract table from page
        table = page.extract_table()

        if table:
            # Skip header row
            for row in table[1:]:
                if row:
                    all_rows.append(row)


# Create DataFrame
df = pd.DataFrame(
    all_rows,
    columns=["S No", "Reg No", "Name", "Roll No", "Attendance"]
)

# Remove empty rows
df = df.dropna(how="all")

# Convert attendance to numeric
df["Attendance"] = pd.to_numeric(
    df["Attendance"],
    errors="coerce"
)

# Display data
print("\n===== ATTENDANCE DATA =====\n")
print(df)

# Display basic information
print("\n===== DATA INFORMATION =====\n")
print(df.info())

# Save extracted data
df.to_csv("data/attendance.csv", index=False)

print("\nData successfully saved to data/attendance.csv")