# Write your MySQL query statement below
-- select s.student_id,student_name,subject_name,attended_exams
-- from Students s join examinations e on e.student_id=s.student_id
-- join (select count(*) attended_exams from examinations group by subject_name) exam;

select s.student_id,
       s.student_name,
       sub.subject_name,
       count(e.student_id) attended_exams
from students s 
cross join subjects sub 
left join examinations e 
on e.student_id=s.student_id 
and e.subject_name=sub.subject_name 
group by s.student_id,s.student_name,sub.subject_name
order by s.student_id,sub.subject_name;