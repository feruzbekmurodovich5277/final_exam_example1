create database mars_exploration_db;
USE mars_exploration_db;
create table astronauts(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    flight_hours INT NOT NULL,
    mission_count INT DEFAULT 0,
    weightless_pay DECIMAL(10,2) NOT NULL,
    target_planet VARCHAR(100));

INSERT INTO astronauts(name, specialization, flight_hours, mission_count, weightless_pay,target_planet) VALUES ('Akmal Karimov', 'Pilot', 3200, 5, 18500000.00, 'Mars'),
    ('Dilnoza Yuldasheva', 'Scientist', 2800, 4, 17200000.00, 'Moon'),
    ('Rustam Abdullayev', 'Engineer', 4100, 6, 19800000.00, 'Mars'),
    ('Malika Ismoilova', 'Medic', 1900, 3, 15500000.00, 'Moon'),
    ('Bekzod Tursunov', 'Scientist', 3600, 5, 18900000.00, 'Jupiter'),
    ('Shahnoza Aliyeva', 'Engineer', 2500, 4, 16800000.00, 'Mars'),
    ('Sardor Usmonov', 'Pilot', 4700, 7, 21500000.00, 'Mars'),
    ('Nodira Rahimova', 'Scientist', 2200, 3, 16000000.00, 'Moon'),
    ('Jasur Qodirov', 'Medic', 1400, 2, 14200000.00, 'Mars'),
    ('Kamola Sobirova', 'Engineer', 3900, 6, 20200000.00, 'Jupiter'),
    ('Azizbek Mirzayev', 'Pilot', 5100, 8, 22800000.00, 'Mars'),
    ('Laylo Ergasheva', 'Scientist', 3000, 4, 17500000.00, 'Jupiter');
   --  for check
select * from astronauts;

select * from astronauts where specialization = "Scientist";

-- or

select name from astronauts where specialization = "Scientist";

select * from astronauts order by flight_hours desc limit 3;

select * from astronauts order by flight_hours asc limit 3; 

select * from astronauts where target_planet="Mars";

SELECT specialization, AVG(weightless_pay) from astronauts group by specialization;

-- or

SELECT specialization as Mutaxassisligi, AVG(weightless_pay) as Vaznsizlik_tolovi from astronauts group by specialization;