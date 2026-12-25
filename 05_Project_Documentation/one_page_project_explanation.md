# HR Employee Attrition Analysis

## Business problem

HR needs to understand employee attrition and identify workforce groups associated with leaving so retention efforts can be prioritized.

## Objective

Calculate attrition rates for departments, roles, overtime status, age groups, income groups, tenure bands, and satisfaction levels.

## Dataset

The project uses the IBM HR Analytics Employee Attrition dataset with 1,470 employees and 35 original columns. The original CSV is preserved in `01_Raw_Data`.

## Tools

Python, pandas, SQLite, Excel/WPS, an HTML dashboard, charts, GitHub, and Power BI dashboard specifications.

## Data cleaning

No missing values or duplicate employee numbers were found. The constant columns EmployeeCount, Over18, and StandardHours were removed. AttritionFlag was created as 1 for Yes and 0 for No. Age, income, and tenure bands were added for reporting.

## SQL analysis

SQL queries calculate the overall attrition rate and compare attrition across department, job role, overtime, age, income, tenure, and job satisfaction.

## Dashboard

The HTML dashboard is a static implemented dashboard backed by real values and chart files. It includes KPI cards and charts for overall attrition, department, overtime, and job role. It is not a native Power BI `.pbix` file.

## Five key insights

1. 237 of 1,470 employees left, producing a 16.12% attrition rate.
2. Overtime employees had 30.53% attrition compared with 10.44% for non-overtime employees.
3. Sales Representatives had the highest role attrition at 39.76%.
4. Employees aged 18-24 had 39.18% attrition.
5. Employees with 0-2 years at the company had 29.82% attrition versus 8.13% for employees with 11+ years.

## Business recommendations

Review overtime workloads, improve early-career support and onboarding, provide targeted Sales Representative retention plans, examine compensation progression, and monitor low-satisfaction groups.

## Limitations

This dataset shows associations, not causation. It does not prove that overtime or tenure directly cause attrition. It is not a controlled experiment and may omit important reasons for employee departure. Small groups can produce unstable percentages.

## Correlation vs causation

A higher attrition rate in a group means employees in that group and attrition are associated. It does not prove that the group characteristic caused attrition.

## Conclusion

The project demonstrates an end-to-end HR analysis and identifies clear areas for follow-up. It should be used to guide further research and controlled retention programs, not as proof of cause.
