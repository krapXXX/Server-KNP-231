
import requests
from datetime import datetime

# Введення дати
while True:
    try:
        date_input = input("Введіть дату (ДД.ММ.РРРР): ")
        date = datetime.strptime(date_input, "%d.%m.%Y").date()

        if date >= datetime.now().date():
            print("Дата повинна бути в минулому!")
            continue

        break

    except ValueError:
        print("Неправильний формат дати!")

# Форматування дати для API
api_date = date.strftime("%Y%m%d")

url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

params = {
    "date": api_date,
    "json": ""
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    currencies = response.json()

    if not currencies:
        print("На задану дату дані відсутні!")

    else:
        while True:
            search = input("Введіть назву або код валюти: ").strip().lower()

            if not search:
                print("Введіть назву валюти!")
                continue

            found = False

            for currency in currencies:
                if (search == currency["cc"].lower()
                        or search in currency["txt"].lower()):

                    print("\nДата:", currency["exchangedate"])
                    print("Назва:", currency["txt"])
                    print("Код:", currency["cc"])
                    print("Курс:", currency["rate"], "грн")

                    found = True

            if found:
                break

            print("Валюту не знайдено! Спробуйте ще раз.")

except requests.RequestException as error:
    print("Помилка запиту:", error)
