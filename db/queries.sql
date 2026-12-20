-- SQL-ЗАПРОСЫ

-- 1. SQL-запрос по повторным сбоям
SELECT
applications.id_computer, computer_info.inventory_number, COUNT(applications.id_computer) as count_computer_application
FROM applications
INNER JOIN computers as computer_info ON applications.id_computer = computer_info.id
GROUP BY computer_info.inventory_number, applications.id_computer
HAVING COUNT(applications.id_computer) > 1;

-- 2. SQL-запрос по открытым обращениям
SELECT
computer_info.inventory_number, category_info.breaking, applications.name, applications.time_departure, applications.status
FROM applications
INNER JOIN categories as category_info ON applications.id_category = category_info.id
INNER JOIN computers as computer_info ON applications.id_computer = computer_info.id
WHERE applications.status = 1;

-- 3. SQL-запрос для подсчета ВСЕХ заявок
SELECT COUNT(*) as total_applications FROM applications;

-- 4. SQL-запрос для подсчета среднего времени закрытия (использовать только те заявки, у которых status = 0)
SELECT
ROUND((AVG(julianday(time_close) - julianday(time_departure)) * 24), 2) AS avr_ticket_resolution_time_hour
FROM applications
WHERE status = 0 AND time_close IS NOT NULL;

-- 5. SQL-запрос для вывода пяти первых строк таблицы с временем, за которое была закрыта заявка (в часах)
SELECT
*, ((julianday(time_close) - julianday(time_departure)) * 24) AS time_lead
FROM applications
WHERE status = 0 AND time_close IS NOT NULL
ORDER BY id LIMIT 5;

-- 6. SQL-запрос для подсчета среднего значения времени закрытия заявок для первых пяти в таблице (в часах)
SELECT
ROUND((AVG(julianday(time_close) - julianday(time_departure)) * 24), 2) AS avr_ticket_resolution_time_hour
FROM applications
WHERE status = 0 AND time_close IS NOT NULL AND id in (40, 41, 42, 43, 44);



