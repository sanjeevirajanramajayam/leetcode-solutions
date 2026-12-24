# Write your MySQL query statement below
select a.student_id, a.student_name, a.subject_name, COALESCE(cnt, 0) as attended_exams from
(select * from students s join subjects su) as a
left join 
(select student_id, subject_name, count(*) as cnt from examinations group by student_id, subject_name) as b
on a.student_id = b.student_id and a.subject_name = b.subject_name
order by a.student_id, a.subject_name