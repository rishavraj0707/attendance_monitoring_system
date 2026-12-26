import pandas as pd


# Load attendance data
attendance_df = pd.read_csv("data/attendance.csv")

# Load student email data
students_df = pd.read_csv("data/students.csv")


# Merge using Registration Number
final_df = pd.merge(
    attendance_df,
    students_df[["Reg No", "Email"]],
    on="Reg No",
    how="left"
)


# Display final data
print("\n===== FINAL STUDENT DATA =====\n")
print(final_df.to_string(index=False))


# Check students whose email is missing
missing_email = final_df[final_df["Email"].isna()]

if len(missing_email) > 0:
    print("\n===== EMAIL NOT FOUND =====\n")
    print(
        missing_email[
            ["Reg No", "Name", "Attendance"]
        ].to_string(index=False)
    )
else:
    print("\nAll students have an email address.")


# Save final data
final_df.to_csv("data/final_data.csv", index=False)

print("\nFinal data saved to data/final_data.csv")