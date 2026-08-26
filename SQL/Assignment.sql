CREATE DATABASE Office1;

Create Table Employees(
EmpID int primary key,
FirstName varchar(30),
LastName varchar(30),
Departement varchar(20),
Salary Int,
HireDate date
);

drop table Employee1;

select * from Employees;

-- Q1
INSERT INTO Employees
(EmpID, FirstName, LastName, Departement, Salary, HireDate)
Values
(101, "Alice", "Johnson", "IT", 6500, '2020-03-15'),
(102, "Mark", "Rivera", "HR", 4800, '2019-07-22'),
(103, "Sophia", "Lee", "Finance", 7200, '2021-11-10'),
(104, "Daniel", "Kim", "IT", 5800, '2018-11-05'),
(105, "Emma", "Brown", "Marketing", 5300, '2022-04-18'),
(106, "Liam", "patel", "Finance", 6900, '2020-09-29'),
(107, "Olivia", "Gracia", "HR", 6460, '2017-06-30'),
(108, "Noah", "Thompson", "IT", 7500, '2023-02-12'),
(109, "Ava", "Martinez", "Marketing", 5100, '2019-12-02'),
(110, "Ethan", "Davis", "Finance", 8000, '2016-05-14');

-- Q2
Select FirstName, LastName, Salary from Employees;

-- Q3
Select FirstName, LastName, departement
From Employees
where departement = "IT";

-- Q4
Select FirstName, LastName, Salary
From Employees
where (Salary >= 6000);

-- Q5
SELECT firstName, LastName, HireDate
FROM Employees
order by HireDate desc;

-- Q6
Select  distinct departement
From Employees;

-- Q7
Select FirstName
From Employees
where FirstName LIKE 'A%';

-- Q8
select * from Employees
where ( salary >= 4000 and salary <= 7000);

-- Q9
SELECT departement, Avg(Salary)
FROM Employees
group by departement;

-- Q10
Select departement, count(departement)
FROM Employees
GROUP BY departement
having count(departement) >= 3;













