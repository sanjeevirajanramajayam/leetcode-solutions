# Write your MySQL query statement below
select p.machine_id, round(avg(time), 3) as processing_time from (
select machine_id, process_id, max(timestamp) - min(timestamp) as time from activity group by machine_id, process_id 
) as p group by p.machine_id