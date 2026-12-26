import pandas as pd


# Load final merged data
df = pd.read_csv("data/final_data.csv")


# Find students with attendance below 75%
low_attendance = df[df["Attendance"] < 75]


print("\n===== STUDENTS BELOW 75% =====\n")

if low_attendance.empty:
    print("No student has attendance below 75%.")

else:
    print(
        low_attendance[
            ["Reg No", "Name", "Attendance", "Email"]
        ].to_string(index=False)
    )


# Save warning list
low_attendance.to_csv(
    "data/low_attendance.csv",
    index=False
)


print("\nLow attendance list saved to data/low_attendance.csv")