# HR Employee Attrition Analysis — Project Report

## 1. Business problem

HR needs to identify patterns associated with employee attrition so it can prioritize retention actions.

## 2. Data quality

The dataset contains 1,470 employees and 35 columns. There are no missing values, duplicate rows, or duplicate EmployeeNumber values. EmployeeCount, Over18, and StandardHours are constant and provide no analytic value.

## 3. Cleaning decisions

The original CSV was preserved. Constant columns were removed. EmployeeNumber duplicates were checked and none were found. Attrition was converted into AttritionFlag. Age, income, and tenure bands were added for clear reporting.

## 4. KPIs

237 of 1,470 employees left, producing a 16.12% attrition rate.

## 5. Insights

- Overtime employees: 30.53% attrition.
- Non-overtime employees: 10.44% attrition.
- Sales department: 20.63% attrition.
- Sales Representative role: 39.76% attrition.
- Employees aged 18-24: 39.18% attrition.
- Lowest income quarter: 29.27% attrition.
- Employees with 0-2 years tenure: 29.82% attrition.
- Low job satisfaction: 22.84% attrition.

## 6. Recommendations

Review overtime workloads, improve early-career retention, target Sales Representative support, investigate compensation progression, and improve early-tenure onboarding.

## 7. Correlation and causation

The analysis shows associations and group differences. It cannot prove cause. Managers should treat the findings as a starting point for follow-up surveys, pilots, and controlled retention experiments.
