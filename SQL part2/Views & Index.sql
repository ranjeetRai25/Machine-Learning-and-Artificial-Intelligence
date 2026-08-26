
SELECT * FROM customers;
SELECT * FROM orders;


CREATE VIEW view1 as
SELECT customer_id, name FROM customers;

SELECT * from view1;


CREATE VIEW view2 as
SELECT c.customer_id, c.name, o.order_id
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.cutomer_id;


SELECT * from view2;

-- Index in SQL

CREATE TABLE account (
account_id INT Primary key,
name varchar(20),
balance DECIMAL(10, 2),
branch varchar(20)
);

INSERT INTO account VALUES
(1,"Adam", 500.00, "Mumbai"),
(2, "Bob", 300.00, "Delhi"),
(3, "Charlie", 700.00, "Banglore"),
(4, "David", 1000.00, "Noida");

Select * from account;

CREATE INDEX idx_branch ON account(branch);


SHOW INDEX from account;


CREATE INDEX idx2 ON account(branch, balance);

DROP INDEX idx2 ON account;
