set character_set_client = utf8mb4;
set character_set_connection = utf8mb4;
set character_set_results = utf8mb4;
set names utf8mb4 collate utf8mb4_unicode_ci;

create database if not exists student_management default character set utf8mb4 collate utf8mb4_unicode_ci;

use student_management;

drop table if exists students;

create table students (
    id int primary key auto_increment,
    student_no varchar(30) not null unique,
    name varchar(50) not null,
    age int not null,
    major varchar(100) not null,
    phone varchar(30),
    created_at timestamp default current_timestamp
) default character set utf8mb4 collate utf8mb4_unicode_ci;

insert into students(student_no, name, age, major, phone) values
( '2024001', convert(0xE5BCA0E4B889 using utf8mb4), 20, convert(0xE8AEA1E7AE97E69CBAE7A791E5ADA6E4B88EE68A80E69CAF using utf8mb4), '13800000001'),
( '2024002', convert(0xE69D8EE59B9B using utf8mb4), 21, convert(0xE8BDAFE4BBB6E5B7A5E7A88B using utf8mb4), '13800000002'),
( '2024003', convert(0xE78E8BE4BA94 using utf8mb4), 19, convert(0xE4BABAE5B7A5E699BAE883BD using utf8mb4), '13800000003')
on duplicate key update name = values(name), age = values(age), major = values(major), phone = values(phone);
