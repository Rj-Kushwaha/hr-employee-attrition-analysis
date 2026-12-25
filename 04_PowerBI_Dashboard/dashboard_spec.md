# HR Dashboard Specification

## Page layout

- Header: HR Employee Attrition Analysis
- KPI cards: Employees, Attrition Count, Attrition Rate
- Donut or bar: Attrition Yes/No
- Bar chart: Department attrition rate
- Bar chart: Job role attrition rate
- Bar chart: Overtime attrition rate
- Slicers: Department, Gender, JobRole, OverTime

## Measures

- Employees = COUNT(hr_attrition[EmployeeNumber])
- Employees Leaving = SUM(hr_attrition[AttritionFlag])
- Attrition Rate = DIVIDE([Employees Leaving], [Employees], 0)
