# Write your MySQL query statement below
select customer_number from Orders group by customer_number order by count(customer_number) desc Limit 1;

-- The key distinction:
-- - GROUP BY — create groups.
-- - COUNT() — count rows in each group.
-- - HAVING — filter groups based on a condition.
-- - ORDER BY — sort groups.
-- - LIMIT — select a certain number of results.
-- For questions asking for the highest or lowest count, remember the pattern GROUP BY + ORDER BY + LIMIT