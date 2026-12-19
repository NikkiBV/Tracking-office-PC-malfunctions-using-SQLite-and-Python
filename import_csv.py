from contextlib import closing 
import sqlite3
from utils import helpers

CSV_PATH = "table-requests.csv"
DB_PATH = "db/office.db"

rows = helpers.read_csv(csv_path=CSV_PATH)      # список из словарей

list_errors = []
successful_import, unsuccessful_import = 0, 0

with closing(helpers.get_connection(db_path=DB_PATH)) as conn:
    cursor = conn.cursor()      # с помощью этой переменной будут передаваться sql-запросы

    for row_num, row in enumerate(rows, start=2):
        data_appeals_list = []

        for key, value in row.items():
            if key == 'id_computer':
                data_appeals_list.append(int(value))

            elif key == 'id_category':
                data_appeals_list.append(int(value))

            elif key == 'name':
                data_appeals_list.append(value)

            elif key == 'status':
                data_appeals_list.append(int(value))

            elif key == 'time_departure':
                data_appeals_list.append(value)

            elif key == 'time_close':
                if value.strip() == "":
                    data_appeals_list.append(None)
                else:
                    data_appeals_list.append(value)

        try:
            cursor.execute("INSERT INTO applications (id_computer, id_category, name, status, time_departure, time_close) VALUES (?, ?, ?, ?, ?, ?)", data_appeals_list)
            successful_import += 1
        except (sqlite3.IntegrityError, sqlite3.DataError) as er:
            list_errors.append({"row_num": row_num, "row": row, "current_error": str(er)})
            unsuccessful_import += 1

    conn.commit()

print(f"\nВсего строк: {successful_import + unsuccessful_import}")
print(f"Успешно ипортировано строк: {successful_import}")
print(f"Строк с ошибками: {unsuccessful_import}")

if list_errors:
    print(f"\nОшибки при импорте:")
    for error_info in list_errors:
        print(f"    Строка {error_info['row_num']}. Отправитель: {error_info['row']['name']}, ПК: {error_info['row']['id_computer']}, ошибка: {error_info['current_error']}")
