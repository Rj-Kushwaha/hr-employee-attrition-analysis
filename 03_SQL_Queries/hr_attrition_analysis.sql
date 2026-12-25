-- 1. Overall employee and attrition KPIs
SELECT
    COUNT(*) AS employees,
    SUM(AttritionFlag) AS employees_who_left,
    ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition;

-- 2. Attrition by department
SELECT Department,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY Department
ORDER BY attrition_rate_pct DESC;

-- 3. Attrition by job role
SELECT JobRole,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY JobRole
ORDER BY attrition_rate_pct DESC;

-- 4. Attrition by overtime
SELECT OverTime,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY OverTime
ORDER BY attrition_rate_pct DESC;

-- 5. Attrition by age group
SELECT AgeGroup,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY AgeGroup
ORDER BY AgeGroup;

-- 6. Attrition by monthly income quarter
SELECT IncomeGroup,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY IncomeGroup
ORDER BY IncomeGroup;

-- 7. Attrition by tenure
SELECT TenureGroup,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY TenureGroup
ORDER BY TenureGroup;

-- 8. Attrition by job satisfaction
SELECT JobSatisfaction,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS employees_who_left,
       ROUND(100.0 * SUM(AttritionFlag) / COUNT(*), 2) AS attrition_rate_pct
FROM hr_attrition
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;
