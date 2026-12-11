
import mysql.connector
import json
from datetime import datetime

with open("db.json", "r") as file:
    db_ini = json.load(file)

db_connection = None


def connect_db():
    global db_connection

    try:
        db_connection = mysql.connector.connect(**db_ini)

    except mysql.connector.Error as err:
        print("Помилка підключення:", err)

    else:
        print("Connection OK")


def days_from_year_start():

    # Введення та перевірка дати
    while True:
        try:
            date_input = input("Введіть дату (ДД.ММ.РРРР): ")
            date = datetime.strptime(date_input, "%d.%m.%Y").date()

            if date.year < 1000:
                print("Рік повинен бути не менше 1000!")
                continue

            break

        except ValueError:
            print("Некоректна дата! Спробуйте ще раз.")

    # Програмне визначення початку року
    start_of_year = date.replace(month=1, day=1)

    # Підключення до бази даних
    if db_connection is None:
        connect_db()

        if db_connection is None:
            return

    # Параметризований SQL-запит
    sql = "SELECT DATEDIFF(%s, %s) AS days"

    try:
        with db_connection.cursor(dictionary=True) as cursor:

            cursor.execute(sql, (date, start_of_year))

            row = cursor.fetchone()

            print("\nВведена дата:", date.strftime("%d.%m.%Y"))
            print("Початок року:", start_of_year.strftime("%d.%m.%Y"))
            print("Кількість днів від початку року:", row["days"])

    except mysql.connector.Error as err:
        print("Помилка SQL:", err)


def main():
    try:
        days_from_year_start()

    finally:
        if db_connection is not None:
            db_connection.close()


if __name__ == "__main__":
    main()
