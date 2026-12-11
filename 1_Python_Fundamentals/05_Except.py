# Виняткові ситуації. Робота з винятками
# Виняткова ситуація - перехід режиму виконання програми
# від послідовного до аварійного. Якщо виняток
# оброблюється, то робота програми відновлюється в
# точці прийняття винятку, якщо ні - то програма
# завершується помилкою.
# Необхідність винятків - у зупинці роботи конструкторів,
# які іншим способом зупинити неможна. Для інших задач
# це зручність, яка може бути замінена іншими схемами.

def throw_value_error():    # У Python поширеніше "Error"
    raise ValueError        # raise - створення виняткової ситуації


def no_throw():
    pass


def exmp():
    try:                                    # Оброблення винятків можливе
        # throw_value_error()               # лише, якщо вони виникають у блоці
        # no_throw()                        # try
        throw_type_error()
    except ValueError:                      # except - блок приймання винятку
        print("Value Error detected")       # у даному разі - ValueError
    else:                                   # else - виконується у разі успішного
        print("'Else' block executed")      # завершення блоку try

   
def main():
    while True:
        print("\nВиберіть тип винятку:")
        print("1 TypeError")
        print("2 ValueError")
        print("3 OSError")
        print("4 ZeroDivisionError")
        print("5 IndexError")
        print("6 KeyError")
        print("7 NameError")
        print("8 FileNotFoundError")
        print("0 Exit")

        choice = input("Ваш вибір: ")

        if choice == "0":
            break

        try:
            if choice == "1":
                result = 10 + "hello"

            elif choice == "2":
                result = int("hello")

            elif choice == "3":
                raise OSError()

            elif choice == "4":
                result = 10 / 0

            elif choice == "5":
                numbers = [1, 2, 3]
                result = numbers[10]

            elif choice == "6":
                data = {"name": "Arina"}
                result = data["age"]

            elif choice == "7":
                raise NameError()

            elif choice == "8":
                raise FileNotFoundError()

            else:
                print("Невірний вибір")
                continue

        except TypeError:
            print("У програмі оброблено TypeError")

        except ValueError:
            print("У програмі оброблено ValueError")

        except OSError as error:
            print("У програмі оброблено", type(error).__name__)

        except ZeroDivisionError:
            print("У програмі оброблено ZeroDivisionError")

        except IndexError:
            print("У програмі оброблено IndexError")

        except KeyError:
            print("У програмі оброблено KeyError")

        except NameError:
            print("У програмі оброблено NameError")


if __name__ == "__main__":
    main()
