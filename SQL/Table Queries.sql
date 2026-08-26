
-- UPDATE 

UPDATE user
SET followers = 600
WHERE age = 16;

SET SQL_SAFE_UPDATES = 0;

SELECT * FROM user;

-- DELETE

DELETE from user
WHERE age = 14;

SELECT * from user;

-- ALTER 

-- ADD column
ALTER TABLE user
ADD column city varchar(25) default "Delhi";

SELECT * from user;

-- DROP column
alter table user
drop column age;

select * from user;

-- RENAME 
alter table user
Rename	to instaUser;

ALTER TABLE instaUser
Rename to user;

select	 * from user;

-- CHANGE 
ALTER TABLE user
CHANGE COLUMN followers subs INT DEFAULT 0;

SELECT * FROM user;

-- MODIFY
INSERT INTO user
(id, name, email, following)
values
(7, "gemini", "gem@yahoo.in", 145);

ALTER TABLE user
MODIFY subs INT DEFAULT 5;

SELECT * FROM user;

-- TRUNCATE 

drop table post;
TRUNCATE TABLE user; -- here throws error bcoz id is FK in post table

SELECT * FROM user;







