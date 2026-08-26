CREATE DATABASE College;

use college;

CREATE TABLE Teacher (
id INT primary key,
name varchar(30) ,
subject varchar(35),
salary INT 
);

INSERT INTO Teacher
(id, name, subject, salary)
values
(23, "ajay", "math", 50000),
(47, "bharat", "english", 60000),
(18, "chetan", "chemistry", 45000),
(9, "divya", "physics", 75000);


select name, salary
from teacher
where salary > 55000;

ALTER TABLE Teacher
change column salary ctc varchar(30);

ALTER TABLE Teacher
change column ctc salary INT;

update Teacher
set salary = salary + (0.25)*salary;

ALTER TABLE Teacher
ADD column city varchar(20) default "Gurugaon";

select * from Teacher;

ALTER TABLE Teacher 
DROP COLUMN salary;


CREATE TABLE Student_info(
roll_no INT primary key,
name varchar(30),
city varchar(20),
marks INT
);

INSERT INTO Student_info
(roll_no, name, city, marks)
VALUES
(110, "adam", "Delhi", 76),
(108, "bob", "Mumbai", 65),
(124, "casey", "Pune", 94),
(112, "duke", "pune", 80);



select marks 
from student_info
where marks > 75;

select name, city
from student_info;

select distinct city
from student_info;

SELECT city, max(marks)
from student_info
group by city;

SELECT avg(marks)
from student_info;

ALTER TABLE student_info
ADD column grade varchar(20);

select * from Student_info;

UPDATE student_info
SET grade = "O"
WHERE marks >= 80;

UPDATE student_info
SET grade = "A"
WHERE marks > 70 and marks < 80 ;

UPDATE student_info
SET grade = "B"
WHERE marks > 60 and marks < 70 ;

select * from Student_info;






