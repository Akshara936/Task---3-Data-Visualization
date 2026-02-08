import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Get base project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Read cleaned data
df = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

# Ensure outputs folder exists
(BASE_DIR / "outputs").mkdir(exist_ok=True)

# 1. Age Distribution
plt.figure()
sns.histplot(df["age"], bins=10)
plt.title("Age Distribution")
plt.savefig(BASE_DIR / "outputs" / "age_distribution.png")
plt.close()

# 2. Gender Distribution
plt.figure()
df["gender"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.savefig(BASE_DIR / "outputs" / "gender_distribution.png")
plt.close()

# 3. Age vs Marks
plt.figure()
plt.scatter(df["age"], df["marks"])
plt.xlabel("Age")
plt.ylabel("Marks")
plt.title("Age vs Marks")
plt.savefig(BASE_DIR / "outputs" / "age_vs_marks.png")
plt.close()

print("Visualization completed successfully")
