# Write your MySQL query statement below
select a.name as "Employee" from Employee as a join Employee as b on a.managerId = b.id where a.salary > b.salary;

-- using IN:
-- SELECT name AS Employee
-- FROM Employee
-- WHERE id IN (
--     SELECT a.id
--     FROM Employee AS a
--     JOIN Employee AS b
--     ON a.managerId = b.id
--     WHERE a.salary > b.salary
-- );