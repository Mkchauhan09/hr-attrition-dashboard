-- Load the CSV into a table named employees before running these queries.

-- 1. Overall attrition
SELECT COUNT(*) AS total_records,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_cases,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS attrition_rate_percent
FROM employees;

-- 2. Attrition by department
SELECT Department, COUNT(*) AS employee_records,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_cases,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS attrition_rate_percent
FROM employees
GROUP BY Department
ORDER BY attrition_rate_percent DESC;

-- 3. Attrition by job role
SELECT JobRole, COUNT(*) AS employee_records,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_cases,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS attrition_rate_percent
FROM employees
GROUP BY JobRole
ORDER BY attrition_rate_percent DESC;

-- 4. Overtime and attrition
SELECT OverTime, COUNT(*) AS employee_records,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_cases,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS attrition_rate_percent
FROM employees
GROUP BY OverTime;

-- 5. Work-life balance and attrition
SELECT WorkLifeBalance, COUNT(*) AS employee_records,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_cases,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS attrition_rate_percent
FROM employees
GROUP BY WorkLifeBalance
ORDER BY WorkLifeBalance;

-- 6. Average tenure by attrition group
SELECT Attrition, COUNT(*) AS employee_records,
       ROUND(AVG(YearsAtCompany), 2) AS average_years_at_company,
       ROUND(AVG(TotalWorkingYears), 2) AS average_total_working_years
FROM employees
GROUP BY Attrition;
