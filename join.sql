USE college;

CREATE TABLE student1(
    stu_id INT PRIMARY KEY,
    name VARCHAR(50)
);

INSERT INTO student1
VALUES
(101, 'charan'),
(102, 'nithin'),
(103, 'vamsi'),
(104, 'raju');

CREATE TABLE course1 (
    stu_id INT PRIMARY KEY,
    course VARCHAR(50)
);

INSERT INTO course1
VALUES
(101, 'c'),
(102, 'py'),
(103, 'r'),
(104, 'c++');

SELECT * FROM student1;

SELECT * FROM course1;

SELECT *
FROM student1
LEFT JOIN course1
ON student1.stu_id = course1.stu_id;

SELECT *
FROM student1
INNER JOIN course1
ON student1.stu_id = course1.stu_id;

SELECT *
FROM student1
RIGHT JOIN course1
ON student1.stu_id = course1.stu_id;

SELECT *
FROM student1
LEFT JOIN course1
ON student1.stu_id = course1.stu_id

UNION

SELECT *
FROM student1
RIGHT JOIN course1
ON student1.stu_id = course1.stu_id;