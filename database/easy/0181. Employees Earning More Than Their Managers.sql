--e2 are the employees and e1 are the managers--
SELECT e2.name AS Employee 
FROM Employee AS e1
INNER JOIN Employee AS e2 ON e1.id = e2.managerId
WHERE e1.salary < e2.salary;
