# ============================================================
# Bank Customer Churn Analysis
# Project 2 - Sreiyan A.
# Question: Which customers leave the bank, and why?
# Run: keep this file beside the "data" folder, then run it.
# ============================================================
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "bank_churn.csv"
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)

# ------------------------------------------------------------
# STEP 1: Load the data
# ------------------------------------------------------------
df = pd.read_csv(DATA)
print("Shape (rows, columns):", df.shape)
print(df.head())

# ------------------------------------------------------------
# STEP 2: Check the data (missing values, duplicates)
# ------------------------------------------------------------
print("\nMissing values:", df.isna().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# ------------------------------------------------------------
# STEP 3: The headline - how many customers left?
# Exited = 1 means the customer closed the account.
# ------------------------------------------------------------
total = len(df)
left = int(df["Exited"].sum())
stayed = total - left
churn_rate = df["Exited"].mean() * 100
print(f"\nTotal customers : {total}")
print(f"Left the bank   : {left}")
print(f"Stayed          : {stayed}")
print(f"Churn rate      : {churn_rate:.2f}%")

# Helper: churn % for any grouping column
def churn_by(column):
    return (df.groupby(column)["Exited"].mean() * 100).round(2)

# ------------------------------------------------------------
# STEP 4: Who leaves? Group-by analysis (like a PivotTable)
# ------------------------------------------------------------
print("\n--- Churn % by Geography ---")
print(churn_by("Geography"))

print("\n--- Churn % by Gender ---")
print(churn_by("Gender"))

print("\n--- Churn % by Number of Products ---")
print(churn_by("NumOfProducts"))

print("\n--- Churn % by Active Member (1 = active, 0 = inactive) ---")
print(churn_by("IsActiveMember"))

print("\n--- Churn % by Has Credit Card (1 = yes, 0 = no) ---")
print(churn_by("HasCrCard"))

print("\n--- Churn % by Tenure (years with the bank) ---")
print(churn_by("Tenure"))

# Age groups
df["AgeGroup"] = pd.cut(df["Age"], bins=[17, 30, 40, 50, 60, 100],
                        labels=["18-30", "31-40", "41-50", "51-60", "60+"])
print("\n--- Churn % by Age Group ---")
print(churn_by("AgeGroup"))

# ------------------------------------------------------------
# STEP 5: Money - average balance of stayed vs left
# ------------------------------------------------------------
print("\n--- Average Balance: Stayed (0) vs Left (1) ---")
print(df.groupby("Exited")["Balance"].mean().round(2))

print("\n--- Average Age: Stayed (0) vs Left (1) ---")
print(df.groupby("Exited")["Age"].mean().round(2))

# ------------------------------------------------------------
# STEP 6: Charts
# ------------------------------------------------------------
def bar_chart(series, title, filename, color="#2e6da4"):
    plt.figure(figsize=(7, 4.5))
    series.plot(kind="bar", color=color)
    plt.title(title)
    plt.ylabel("Churn %")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS / filename, dpi=150)
    plt.close()

bar_chart(churn_by("Geography"), "Churn % by Geography", "churn_by_geography.png")
bar_chart(churn_by("NumOfProducts"), "Churn % by Number of Products", "churn_by_products.png", "#c0504d")
bar_chart(churn_by("AgeGroup"), "Churn % by Age Group", "churn_by_age_group.png", "#4f81bd")
bar_chart(churn_by("IsActiveMember"), "Churn % by Active Member (0=No, 1=Yes)", "churn_by_active.png", "#9bbb59")

print("\nCharts saved in the charts folder.")
print("Analysis complete.")
