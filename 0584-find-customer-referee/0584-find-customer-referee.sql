# Write your MySQL query statement below
select name from Customer where referee_id <> 2 or referee_id is NULL;

-- SQL does not treat NULL as a normal value. Comparing NULL with 2 returns UNKNOWN, rather than TRUE.

