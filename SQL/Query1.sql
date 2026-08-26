
-- AND Operator
select name, age, followers
from user
where age >15 AND followers > 200;

-- OR operator
select name, age, followers
from user
where age >15 OR followers > 200;

-- BETWEEN
select name, age, followers
from user
where age BETWEEN 15 AND 17;

-- IN
select name, followers, email
from user
where email IN ("donald@gmail.com","bob123@gmail.com", "abc@gmail.com");

INSERT INTO user
(id, age, name, email, followers, following)
values
(5, 14, "eve", "eve@yahoo.in", 400, 145),
(6, 16, "farah", "farah@gmail.com", 10000, 1000);

-- NOT 
select name, age, email
from user
where age NOT IN (14, 16) ;

-- LIMIT CLAUSE
SELECT name, age, email
from user
LIMIT 2;

-- ORDER by CLAUSE
select name, age, followers
from user
order by followers ASC;

select name, age, followers
from user
order by followers DESC;

-- AGGREGATE FUNCTIONS
SELECT max(followers)
from user;

SELECT count(age)
from user
WHERE age = 14;

SELECT min(age)
from user;

SELECT avg(age)
FROM user;

SELECT sum(followers)
FROM user;

-- GROUP by Clause

SELECT age, count(id)
from user
group by age;

SELECT age, max(followers)
from user
group by age;

-- Having Clause

SELECT age, max(followers)
from user
group by age
HAVING max(followers) > 200;

-- General Order

SELECT age, max(followers)
from user
group by age
HAVING max(followers) > 200
ORDER BY age desc;




