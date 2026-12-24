# Write your MySQL query statement below
select p.person_name from (
select q2.person_name, sum(q1.weight) as wt from queue q1  join queue q2 on  q1.turn <= q2.turn group by q2.turn having wt <= 1000 order by wt desc limit 1
) p
