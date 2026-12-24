# Write your MySQL query statement below
(select name as results from movierating mr join users u on u.user_id = mr.user_id group by mr.user_id order by count(*) desc, u.name limit 1)
union all
(select m.title as results from movierating mr join movies m on m.movie_id = mr.movie_id where month(created_at) = 2 and year(created_at) = 2020 group by mr.movie_id order by avg(rating) desc, title limit 1)