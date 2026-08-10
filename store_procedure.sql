CREATE DATABASE student;

USE student;

CREATE TABLE student1(
    roll_num INT,
    name VARCHAR(50),
    dept_id INT,
    dept_name VARCHAR(50)
);

DESC student1;

INSERT INTO student1 VALUES
(101, 'Vamsi', 1, 'Computer Science'),
(102, 'Rahul', 2, 'Mechanical'),
(103, 'Priya', 1, 'Computer Science'),
(104, 'Arun', 3, 'Electronics'),
(105, 'Nithin', 2, 'Mechanical');

SELECT * FROM student1;

USE student;

DELIMITER //

CREATE PROCEDURE get_student1_dept(
in std_id int
)
BEGIN
    SELECT * FROM student1 where std_id = roll_num;
END //

DELIMITER ;

CALL get_student1_depart(103);


DELIMITER //

USE student;

DROP PROCEDURE IF EXISTS get_student1_dept;

DELIMITER //

CREATE PROCEDURE get_student1_dept(
    IN std_id INT
)
BEGIN
    SELECT *
    FROM student1
    WHERE dept_id >= std_id;
END //

DELIMITER ;

CALL get_student1_dept(1);

use student;
ALTER TABLE student1
ADD marks INT;


