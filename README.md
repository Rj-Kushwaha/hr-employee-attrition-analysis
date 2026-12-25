# HR Employee Attrition Analysis

A complete beginner-friendly analysis of 1,470 IBM employee records.

## Business problem

The HR team needs to understand which workforce factors are associated with employee attrition and where retention interventions may be most useful.

## Objective

Calculate the employee attrition rate and identify workforce groups associated with higher attrition so HR can prioritize further investigation and retention actions.

## Dataset

- Source: IBM HR Analytics Employee Attrition dataset distributed through Kaggle
- Original file: `01_Raw_Data/WA_Fn-UseC_-HR-Employee-Attrition.csv`
- Dataset page: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

## Tools

Python, pandas, SQLite, Excel/WPS, HTML dashboard, GitHub, and Power BI specification files.

## Workflow

1. Preserve the original CSV in `01_Raw_Data`.
2. Check missing values, duplicate employees, and constant columns.
3. Clean and add reporting groups with `07_Python_Scripts/clean_and_analyze_hr.py`.
4. Analyze groups with SQLite and `03_SQL_Queries/hr_attrition_analysis.sql`.
5. Review the screenshots and HTML dashboard in `04_PowerBI_Dashboard`.
6. Read `05_Project_Documentation/project_report.md` for the complete findings.

## Cleaning summary

- Preserved the original CSV unchanged.
- Found no missing values.
- Found no duplicate employee rows or duplicate employee numbers.
- Removed three constant columns: EmployeeCount, Over18, and StandardHours.
- Added AttritionFlag: 1 for Yes and 0 for No.
- Added AgeGroup, IncomeGroup, and TenureGroup for easier analysis.
- Final dataset: 1,470 employee rows.

## Verified KPIs

| KPI | Value |
|---|---:|
| Employees | 1,470 |
| Employees leaving | 237 |
| Attrition rate | 16.12% |
| Average monthly income | 6,502.93 |
| Average age | 36.92 |
| Average tenure | 7.01 years |

## Dashboard

This is a static HTML dashboard with real values and chart images, not a native Power BI `.pbix` file.

![Employee Attrition Overview](06_Screenshots/attrition_overview.png)
![Attrition by Department](06_Screenshots/attrition_by_department.png)
![Attrition by Overtime](06_Screenshots/attrition_by_overtime.png)
![Attrition by Job Role](06_Screenshots/attrition_by_job_role.png)

Open `04_PowerBI_Dashboard/hr_attrition_dashboard.html` directly in Safari or double-click it from Finder. For HTTP viewing:

```bash
python3 -m http.server 8765
```

Then open `http://127.0.0.1:8765/04_PowerBI_Dashboard/hr_attrition_dashboard.html`.

## Genuine insights

1. Employees working overtime had a 30.53% attrition rate versus 10.44% for employees not working overtime.
2. Sales had the highest department attrition rate at 20.63%.
3. Sales Representatives had 39.76% attrition, the highest role shown.
4. Employees aged 18-24 had 39.18% attrition.
5. The lowest income quarter had 29.27% attrition, compared with 10.33% in the highest quarter.
6. Employees with 0-2 years at the company had 29.82% attrition, compared with 8.13% for 11+ years.

## Business recommendations

1. Review overtime workload and compensation, especially for roles with high overtime attrition.
2. Create a targeted Sales Representative retention plan.
3. Strengthen onboarding and 30/60/90-day support for employees in their first two years.
4. Add early-career career plans and mentoring for employees aged 18-24.
5. Review pay progression and career opportunities in the lowest income quarter.

## Correlation vs causation

These findings show differences in the dataset. They do not prove that overtime, age, income, or tenure cause attrition. A change in one metric can be connected to many unmeasured factors.

## Limitations

This is a cross-sectional employee dataset, not a controlled experiment. It does not prove causation and does not include every possible reason for leaving. Small employee groups can produce unstable percentages. Findings should guide further HR research and pilot programs.

## Conclusion

The overall attrition rate is 16.12%. Overtime, lower income, early tenure, young age, Sales roles, and low satisfaction groups show higher attrition and are priorities for follow-up, not automatic proof of cause.

## Reproduce

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pandas openpyxl matplotlib seaborn
.venv/bin/python "07_Python_Scripts/clean_and_analyze_hr.py"
```
