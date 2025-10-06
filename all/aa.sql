USE company;
CREATE TABLE example(
    employee_id INT PRIMARY KEY,
    first_name VARCHAR (50),
    last_name VARCHAR (50),
    department VARCHAR (50),
    salary DECIMAL (10,2)

);

INSERT INTO example(employee_id, first_name, last_name, department, salary )
VALUES
(1, 'John', 'Meda', 'IT', 50000.00);

SELECT * FROM example;
