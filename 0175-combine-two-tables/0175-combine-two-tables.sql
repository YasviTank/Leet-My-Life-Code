# Write your MySQL query statement below
select p.firstName, p.lastName, a.city, a.state from person as p Left join address as a on p.personID = a.personID;  