# Write your MySQL query statement below
select q.user_id, coalesce(confirmation_rate, 0) as confirmation_rate from
(select user_id from Signups) as q left join
(select user_id, round(sum(action = 'confirmed')/count(*),2) as confirmation_rate from confirmations group by user_id) as p on p.user_id = q.user_id
