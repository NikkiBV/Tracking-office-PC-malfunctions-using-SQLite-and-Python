/*
IGNORE, чтобы код не упал с ошибкой при повторном запуске
(потому что в таблицах есть поля UNIQUE)
*/

INSERT OR IGNORE INTO computers (inventory_number, location) VALUES
    ('INV-101', 'Кабинет логистики 101'),
    ('INV-102', 'Кабинет логистики 102'),
    ('INV-201', 'Склад, кабинет 201'),
    ('INV-301', 'Бухгалтерия, кабинет 301'),
    ('INV-302', 'Отдел кадров, кабинет 302'),
    ('INV-401', 'IT-отдел, кабинет 401');

INSERT OR IGNORE INTO categories (breaking) VALUES
    ('will not turn on'),
    ('no network'),
    ('insufficient permissions'),
    ('other');
