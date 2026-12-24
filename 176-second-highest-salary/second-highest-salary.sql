# Write your MySQL query statement below
select max(salary) as SecondHighestSalary from (
select *, dense_rank() over (order by salary desc) as bank from employee 
) p where p.bank = 2