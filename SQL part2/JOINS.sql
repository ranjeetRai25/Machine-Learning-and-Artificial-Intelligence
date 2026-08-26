CREATE TABLE customers (
customer_id int primary key,
name varchar(20),
city varchar(20)
);

INSERT INTO customers
values
(1, 'Alice', 'mumbai'),
(2, 'Bob', 'Delhi'),
(3, 'Charlie', 'Banglore'),
(4, 'David', 'mumbai');

Create table orders (
order_id int primary key,
customer_id int,
amount int
);

INSERT INTO orders
values
(101, 1, 500),
(102, 1, 900),
(103, 2, 300),
(104, 5, 700);

select * from customers;
select * from orders;


-- Inner Join
SELECT * 
from customers c
inner join orders o
on c.customer_id = o.cutomer_id;

SELECT c.customer_id, o.order_id, c.name
from customers c
inner join orders o
on c.customer_id = o.cutomer_id;


-- LEFT JOINS
SELECT *
from customers c
left join orders o
on c.customer_id = o.cutomer_id;

-- RIGHT JOINS
SELECT *
from customers c
right join orders o
on c.customer_id = o.cutomer_id;

-- OUTER JOIN
SELECT *
from customers c
left join orders o
on c.customer_id = o.cutomer_id
UNION
SELECT *
from customers c
right join orders o
on c.customer_id = o.cutomer_id;

-- CROSS JOIN

SELECT *
FROM customers
CROSS JOIN orders;

-- SELF JOIN
SELECT *
FROM customers as A
JOIN customers as B
ON A.customer_id = B.customer_id;







