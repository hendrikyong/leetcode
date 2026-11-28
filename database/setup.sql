CREATE TABLE Employee (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary INTEGER,
    managerId INTEGER REFERENCES Employee(id)
);

INSERT INTO Employee VALUES
    (3, 'Sam', 60000, NULL),
    (4, 'Max', 90000, NULL),
    (1, 'Joe', 70000, 3),
    (2, 'Henry', 80000, 4);