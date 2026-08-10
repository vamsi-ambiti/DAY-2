create database collage;
use collage;
create table students(
id int primary key,
name varchar(50),
age int,
department varchar(30)
);

desc students;
insert into students values(102,'naveen',12,'ai'),(103,'vamsi',15,'ds'),(104,'nithesh',10,'ml')
select * from students;

alter table students
modify email int;

desc students;


