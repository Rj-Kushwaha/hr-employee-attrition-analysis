# HR Attrition — Beginner Learning Guide

## Attrition rate

Attrition rate = (employees who left / total employees) × 100. In this dataset: (237 / 1,470) × 100 = 16.12%.

## AttritionFlag

The text value Yes/No was converted to 1/0. This makes calculations in SQL and charts easier.

## Why constant columns are removed

EmployeeCount, Over18, and StandardHours have only one value. They add no useful comparison.

## Correlation vs causation

Correlation means two values move in a related pattern. Causation means one value directly changes another. This dataset can identify correlation, not prove causation.

## Dashboard chart meanings

- KPI card shows overall attrition rate.
- Department chart compares departments.
- Overtime chart compares overtime groups.
- Job role chart finds high-risk roles.
- Filters should allow department and overtime analysis.
