# запуск: python setup_db.py из Individual_Assignment_For_Industrial_Internship

import sqlite3

DB_PATH = "db/office.db"        # путь до файла с бд
SQL_PATH = "db/init.sql"        # путь до файла с созданием 
TABLES_PATH = "db/filling-tables-computers-and-categories.sql"

sql_script = open(SQL_PATH, encoding="utf-8").read()   # чтение init.sql
sql_tables_script = open(TABLES_PATH, encoding="utf-8").read()
conn = sqlite3.connect(DB_PATH)     # подкл к бд                 

try:
    conn.execute("PRAGMA foreign_keys = ON")    # вкл проверку внешних ключей (нужно для каждого нового подкл)
    conn.executescript(sql_script)      # выполнение скрипта
    conn.executescript(sql_tables_script)
    conn.commit()   # сохранение
    print("БД создана, таблицы заполнены")  # отладка, потом переписать с использованием logging

# finally вып. и при успехе и при падении кода
finally:
    conn.close()    # закрыть соединение            