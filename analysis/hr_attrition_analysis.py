"""
IBM HR Analytics - Workforce Experience and Retention Intelligence
Educational exploratory data analysis using Python, NumPy, Pandas,
Matplotlib and Seaborn.

Run from the repository root:
    python analysis/hr_attrition_analysis.py

Outputs are saved in analysis/outputs/.
The dataset is a fictional educational sample, not real IBM employee data.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid", context="notebook")

def load_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    df = pd.read_csv(path, encoding="utf-8-sig")
    required = {"Attrition", "Department", "JobRole", "OverTime"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def main() -> None:
    df = load_data(DATA_FILE)
    numeric = df.select_dtypes(include=np.number)
    missing_values = df.isna().sum().sort_values(ascending=False)
    total = len(df)
    exits = int((df["Attrition"] == "Yes").sum())
    rate = exits / total * 100 if total else 0

    overview = pd.DataFrame({
        "Metric": ["Total employee records", "Attrition: Yes", "Attrition rate (%)",
                   "Numeric columns", "Duplicate rows"],
        "Value": [total, exits, round(rate, 2), numeric.shape[1], int(df.duplicated().sum())]
    })
    overview.to_csv(OUTPUT_DIR / "project_overview.csv", index=False)
    numeric.describe().T.to_csv(OUTPUT_DIR / "numeric_descriptive_statistics.csv")
    missing_values.rename("Missing Values").to_csv(OUTPUT_DIR / "missing_values.csv")

    for column in ["Department", "JobRole", "OverTime", "BusinessTravel",
                   "MaritalStatus", "WorkLifeBalance"]:
        if column in df.columns:
            grouped = (df.assign(AttritionFlag=(df["Attrition"] == "Yes").astype(int))
                       .groupby(column, dropna=False)["AttritionFlag"]
                       .agg(EmployeeRecords="count", AttritionCases="sum",
                            AttritionRate="mean").reset_index())
            grouped["AttritionRate"] = (grouped["AttritionRate"] * 100).round(2)
            grouped.to_csv(OUTPUT_DIR / f"attrition_by_{column.lower()}.csv", index=False)

    numeric.corr(numeric_only=True).to_csv(OUTPUT_DIR / "numeric_correlation_matrix.csv")

    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="Attrition", order=["No", "Yes"])
    plt.title("Employee Attrition Distribution")
    plt.xlabel("Attrition")
    plt.ylabel("Number of employee records")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "attrition_distribution.png", dpi=180)
    plt.close()

    dept = df.assign(AttritionFlag=(df["Attrition"] == "Yes").astype(int))
    dept = dept.groupby("Department")["AttritionFlag"].mean().mul(100).reset_index()
    dept = dept.sort_values("AttritionFlag", ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=dept, x="Department", y="AttritionFlag")
    plt.title("Attrition Rate by Department")
    plt.xlabel("Department")
    plt.ylabel("Attrition rate (%)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "attrition_rate_by_department.png", dpi=180)
    plt.close()

    if "MonthlyIncome" in df.columns:
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="Attrition", y="MonthlyIncome", order=["No", "Yes"])
        plt.title("Monthly Income Distribution by Attrition")
        plt.xlabel("Attrition")
        plt.ylabel("Monthly income (currency unspecified)")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "monthly_income_by_attrition.png", dpi=180)
        plt.close()

    print("Analysis completed successfully.")
    print(overview.to_string(index=False))
    print(f"Output folder: {OUTPUT_DIR}")
    print("Descriptive associations do not establish cause and effect.")

if __name__ == "__main__":
    main()
