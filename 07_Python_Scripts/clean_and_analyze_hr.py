import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "01_Raw_Data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
CLEAN_DIR = BASE / "02_Cleaned_Data"
SCREEN_DIR = BASE / "06_Screenshots"
DOC_DIR = BASE / "05_Project_Documentation"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
SCREEN_DIR.mkdir(parents=True, exist_ok=True)
DOC_DIR.mkdir(parents=True, exist_ok=True)

raw = pd.read_csv(RAW)
quality = {
    "rows": len(raw),
    "columns": len(raw.columns),
    "missing_values": int(raw.isna().sum().sum()),
    "duplicate_rows": int(raw.duplicated().sum()),
    "duplicate_employee_numbers": int(raw["EmployeeNumber"].duplicated().sum()),
    "constant_columns": [c for c in raw.columns if raw[c].nunique(dropna=False) == 1],
}

clean = raw.drop(columns=["EmployeeCount", "Over18", "StandardHours"]).copy()
clean = clean.drop_duplicates(subset=["EmployeeNumber"], keep="first")
clean["AttritionFlag"] = (clean["Attrition"] == "Yes").astype(int)
clean["AgeGroup"] = pd.cut(clean["Age"], bins=[17, 24, 34, 44, 54, 100], labels=["18-24", "25-34", "35-44", "45-54", "55+"], include_lowest=True)
clean["IncomeGroup"] = pd.qcut(clean["MonthlyIncome"], q=4, labels=["Low", "Lower-Middle", "Upper-Middle", "High"])
clean["TenureGroup"] = pd.cut(clean["YearsAtCompany"], bins=[-1, 2, 5, 10, 100], labels=["0-2", "3-5", "6-10", "11+"])

clean.to_csv(CLEAN_DIR / "hr_employee_attrition_cleaned.csv", index=False)
clean.to_excel(CLEAN_DIR / "hr_employee_attrition_cleaned.xlsx", index=False)

dept = clean.groupby(["Department", "Attrition"], as_index=False).size()
dept_pivot = clean.groupby("Department")["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
dept_pivot["AttritionRate"] = dept_pivot["mean"]
role = clean.groupby(["JobRole", "Attrition"], as_index=False).size()
role_pivot = clean.groupby("JobRole")["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
role_pivot["AttritionRate"] = role_pivot["mean"]
overtime = clean.groupby(["OverTime", "Attrition"], as_index=False).size()
overtime_pivot = clean.groupby("OverTime")["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
overtime_pivot["AttritionRate"] = overtime_pivot["mean"]
age = clean.groupby("AgeGroup", observed=True)["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
age["AttritionRate"] = age["mean"]
income = clean.groupby("IncomeGroup", observed=True)["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
income["AttritionRate"] = income["mean"]
tenure = clean.groupby("TenureGroup", observed=True)["AttritionFlag"].agg(["count", "sum", "mean"]).reset_index()
tenure["AttritionRate"] = tenure["mean"]

dept_pivot.to_csv(CLEAN_DIR / "attrition_by_department.csv", index=False)
role_pivot.to_csv(CLEAN_DIR / "attrition_by_job_role.csv", index=False)
overtime_pivot.to_csv(CLEAN_DIR / "attrition_by_overtime.csv", index=False)
age.to_csv(CLEAN_DIR / "attrition_by_age_group.csv", index=False)
income.to_csv(CLEAN_DIR / "attrition_by_income_group.csv", index=False)
tenure.to_csv(CLEAN_DIR / "attrition_by_tenure.csv", index=False)

attrition_count = int(clean["AttritionFlag"].sum())
attrition_rate = attrition_count / len(clean)
kpis = {
    "employees": len(clean),
    "employees_attrition_yes": attrition_count,
    "attrition_rate": round(attrition_rate * 100, 2),
    "average_monthly_income": round(float(clean["MonthlyIncome"].mean()), 2),
    "average_age": round(float(clean["Age"].mean()), 2),
    "average_tenure_years": round(float(clean["YearsAtCompany"].mean()), 2),
}
(CLEAN_DIR / "hr_metrics.json").write_text(json.dumps(kpis, indent=2))

plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(9, 5))
counts = clean["Attrition"].value_counts()
ax.bar(counts.index, counts.values, color=["#70AD47", "#C00000"])
ax.set_title("Employee Attrition")
ax.set_xlabel("Attrition")
ax.set_ylabel("Employees")
fig.tight_layout()
fig.savefig(SCREEN_DIR / "attrition_overview.png", dpi=150)
plt.close(fig)

dept_sorted = dept_pivot.sort_values("AttritionRate", ascending=True)
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(dept_sorted["Department"], dept_sorted["AttritionRate"] * 100, color="#ED7D31")
ax.set_title("Attrition Rate by Department")
ax.set_xlabel("Attrition Rate (%)")
fig.tight_layout()
fig.savefig(SCREEN_DIR / "attrition_by_department.png", dpi=150)
plt.close(fig)

role_sorted = role_pivot.sort_values("AttritionRate", ascending=True)
fig, ax = plt.subplots(figsize=(12, 7))
ax.barh(role_sorted["JobRole"], role_sorted["AttritionRate"] * 100, color="#5B9BD5")
ax.set_title("Attrition Rate by Job Role")
ax.set_xlabel("Attrition Rate (%)")
fig.tight_layout()
fig.savefig(SCREEN_DIR / "attrition_by_job_role.png", dpi=150)
plt.close(fig)

ot_sorted = overtime_pivot.sort_values("AttritionRate", ascending=True)
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(ot_sorted["OverTime"], ot_sorted["AttritionRate"] * 100, color="#A5A5A5")
ax.set_title("Attrition Rate by Overtime")
ax.set_xlabel("Attrition Rate (%)")
fig.tight_layout()
fig.savefig(SCREEN_DIR / "attrition_by_overtime.png", dpi=150)
plt.close(fig)

print(json.dumps({"quality": quality, "clean_rows": len(clean), "kpis": kpis}, indent=2))
