# Робота з JSON
import json
from datetime import datetime
# Основні правила JSON:
# 1. Валідним JSON є примітиви:
#    string - "The String" - тільки у ""
#    number - 10, 0.1, 1.2e3
#    bool - true, false
#    null
# 2. Комплексними типами є:
#    array - [JSON, JSON, JSON]
#    object - { "key1": JSON, "key2": JSON }
#
# У Python не всі JSON примітиви відповідають
# внутрішнім типам даних: null <-> None, true/false <-> True/False
# array <-> tuple/list, object <-> dict, number/bignumber <-> int/float
# а також різнотипні дані у масивах

json_str = '''{
    "k1": "The String",
    "Ї":  "Ґрант вітання!",
    "k2": 10,
    "k3": 0.10,
    "k4": 1.2e3,
    "k4": 111111111111111111111,
    "k5": true,
    "k6": false,
    "k7": null,
    "k8": null,
    "arr1": [1,2,3,4,5],
    "arr2": [1, "2", true, null, 0.5],
    "obj": {
        "o1": 0.12345678954645765657565,
        "o2": "null"
    }
}'''

def exmp():
    # str -> data
    json_data = json.loads(json_str)
    print(type(json_data), json_data)  # <class 'dict'> {...}

    for k, v in json_data.items():
        print(k, type(v), v)
        if isinstance(v, dict):
            for k2, v2 in v.items():
                print(k2, type(v2), v2)

    # data -> str
# data_str = json.dumps(json_data, indent=4)
# print("---------------")
# print(data_str)

# # str -> data
# print("---------------")
# json_data_2 = json.loads(json_str_2)
# print(json_data_2)


def main():
    filename = "launches.json"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            launches = json.load(file)
    except FileNotFoundError:
        launches = []

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    launches.append(now)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(launches, file, indent=4)

    print("Журнал запусків:")
    for i, date in enumerate(launches, 1):
        print(i, date)


if __name__ == "__main__":
    main()


# Підсумки:
# запис дробового числа .5 не приймається, тільки 0.5
# інженерний запис 1.2e3 приймається, але не впливає на правила
#     відображення. При виводі бачимо k4 <class 'float'> 1200.0
# довгі дробові числа обмежуються (не округлюються) без
#     формування помилок чи попереджень
# довгі цілі числа сприймаються без обмежень
# логічні (булеві) дані сприймаються, переводяться до True/False
# null сприймається як: k8 <class 'NoneType'> None
# масиви сприймаються як <class 'list'>, змішаність типів
#     у них не є проблемою
# об'єкти сприймаються як <class 'dict'>