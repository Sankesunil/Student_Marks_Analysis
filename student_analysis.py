
import pandas as pd

# Step 1: Load student data
df = pd.read_csv("students.csv")

# Step 2: Calculate total marks
df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)

# Step 3: Calculate average marks
df["Average"] = df["Total"] / 3

# Step 4: Find pass or fail
df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Step 5: Display student details
print("\n===== STUDENT MARKS ANALYSIS =====")
print(df)

# Step 6: Find top student
top_student = df.loc[df["Total"].idxmax()]

print("\nTop Student:", top_student["Name"])
print("Highest Total:", top_student["Total"])

# Step 7: Calculate class average
print("\nClass Average:", df["Average"].mean())



import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Total marks
axes[0].bar(df["Name"], df["Total"])
axes[0].set_title("Student Total Marks")
axes[0].set_xlabel("Student Name")
axes[0].set_ylabel("Total Marks")

# Average marks
axes[1].bar(df["Name"], df["Average"])
axes[1].set_title("Student Average Marks")
axes[1].set_xlabel("Student Name")
axes[1].set_ylabel("Average Marks")

plt.tight_layout()
plt.show()


# Save analysis results to CSV
df.to_csv("student_analysis_report.csv", index=False)

print("\nAnalysis report saved successfully!")
