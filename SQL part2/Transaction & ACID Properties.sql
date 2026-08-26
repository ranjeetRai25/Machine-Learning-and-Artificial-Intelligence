CREATE database Prime;

create table accounts (
id int primary key auto_increment,
name varchar(20),
balance decimal (10, 2)
);

INSERT INTO accounts
(name, balance)
VALUES
("Adam", 500.00),
("Bob", 300.00),
("Charlie", 1000.00);

-- Transaction


-- Start & commit
select * from accounts;

start transaction;

UPDATE accounts SET balance = balance - 50 where id = 1;
UPDATE accounts SET balance = balance + 50 where id = 2;

commit;

-- rollback

start transaction;

UPDATE accounts SET balance = balance - 50 where id = 1;
UPDATE accounts SET balance = balance + 50 where id = 2;

rollback;

select * from accounts;

-- SAVEPOINT

start transaction;

UPDATE accounts SET balance = balance + 1000 where id = 1;
savepoint after_wallet_topup;

UPDATE accounts SET balance = balance + 10 where id = 1;
-- error
ROLLBACK TO after_wallet_topup;

commit;










