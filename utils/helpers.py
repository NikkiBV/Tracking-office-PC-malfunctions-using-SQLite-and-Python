import csv
import sqlite3

# метод с подкл к бд + проверка внешних ключей
def get_connection(db_path: str):
    conn = sqlite3.connect(db_path)     # подк к бд
    conn.execute("PRAGMA foreign_keys = ON")   # проверка внеш ключей (вкл)
    print('Успешное подключение к БД')        # потом заменить на logging
    return conn



# чтение csv 
def read_csv(csv_path: str):
    with open(csv_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        print("CSV-файл успешно прочитан")      # потом заменить на logging
        return list(reader)
