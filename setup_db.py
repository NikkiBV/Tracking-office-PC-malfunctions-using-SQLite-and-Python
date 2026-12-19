from utils import helpers
from contextlib import closing

DB_PATH = "db/office.db"        # путь до файла с бд
SQL_PATH = "db/init.sql"        # путь до файла с созданием 
TABLES_PATH = "db/filling-tables-computers-and-categories.sql"

sql_script = open(SQL_PATH, encoding="utf-8").read()   # чтение init.sql
sql_tables_script = open(TABLES_PATH, encoding="utf-8").read()     # чтение filling-tables-computers-and-categories.sql         

# контекстный менеджер, чтобы соеднение закрывалось само
with closing(helpers.get_connection(db_path=DB_PATH)) as conn:
    conn.executescript(sql_script)      # выполнение скриптов
    conn.executescript(sql_tables_script)   
    conn.commit()       # сохранение
    print("таблицы успешно созданы и заполнены")    # позже заменить на logging