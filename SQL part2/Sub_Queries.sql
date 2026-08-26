SELECT * from customers;
select * from orders;


-- with WHERE

SELECT * 
FROM orders
WHERE amount > (
	SELECT avg(amount)
    from orders
);

-- with SELECT

SELECT name,
	(
		SELECT count(*)
        FROM orders o
        WHERE o.cutomer_id = c.customer_id
	) as orders_count
FROM customers c;

-- with FROM

SELECT
	summary.cutomer_id,
    summary.avg_amount
FROM
	(
		SELECT 
			cutomer_id,
            AVG(amount) as avg_amount
		FROM orders
        GROUP BY cutomer_id
	) as summary;









