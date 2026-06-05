CREATE DATABASE Employeepayroll_db;

USE Employeepayroll_db;

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department VARCHAR(50),
    monthly_salary DECIMAL(10,2)
);

INSERT INTO employees VALUES
(1, 'Hanvika', 'IT', 50000),
(2, 'Kavitha', 'HR', 45000),
(3, 'Neha', 'Finance', 55000);

CREATE TABLE attendance (
    attendance_id INT PRIMARY KEY,
    employee_id INT,
    attendance_date DATE,
    status VARCHAR(10),
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

INSERT INTO attendance VALUES
(101, 1, '2025-06-01', 'Present'),
(102, 2, '2025-06-01', 'Absent'),
(103, 3, '2025-06-01', 'Present');

SELECT e.employee_id,
       e.employee_name,
       COUNT(*) AS total_present_days
FROM employees e
JOIN attendance a
ON e.employee_id = a.employee_id
WHERE a.status = 'Present'
GROUP BY e.employee_id, e.employee_name
ORDER BY total_present_days DESC;

SELECT department,
       SUM(monthly_salary) AS total_salary_expense
FROM employees
GROUP BY department;

SELECT e.employee_id,
       e.employee_name,
       a.attendance_date
FROM employees e
JOIN attendance a
ON e.employee_id = a.employee_id
WHERE a.status = 'Absent'
AND a.attendance_date = '2025-06-01';

SELECT
    e.employee_id,
    e.employee_name,
    e.department,
    COUNT(CASE WHEN a.status='Present' THEN 1 END) AS present_days,
    e.monthly_salary,
    ROUND(
        (e.monthly_salary / 30) *
        COUNT(CASE WHEN a.status='Present' THEN 1 END),
        2
    ) AS payroll_amount
FROM employees e
LEFT JOIN attendance a
ON e.employee_id = a.employee_id
GROUP BY e.employee_id,
         e.employee_name,
         e.department,
         e.monthly_salary;
         
SELECT
    e.employee_id,
    e.employee_name,
    COUNT(CASE WHEN a.status='Present' THEN 1 END) * 100.0 /
    COUNT(*) AS attendance_percentage,
    RANK() OVER (
        ORDER BY
        COUNT(CASE WHEN a.status='Present' THEN 1 END) * 100.0 /
        COUNT(*) DESC
    ) AS attendance_rank
FROM employees e
JOIN attendance a
ON e.employee_id = a.employee_id
GROUP BY e.employee_id, e.employee_name;