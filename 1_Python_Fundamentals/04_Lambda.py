# dсучасних традиціях програмування - утворення
# двох варіантів більшості інструментів у формах
# виразів та інструкцій switch-expression/ switch statement,
# functional statement/functional expression 


def life_demo():
    lam1 = lambda:print('Lambda 1')
    lam1()
 # одна з можливостей функціональних виразів - одноразове 
 # використання об'єктів  (після котрого передається у GC)
 # IIFE (immediately invoked functional expression)
    (lambda:print('Lambda IIFE') )()
 # IIFE покращують безпеку коду - можливіс ть повторного виклику 
 # невілюється (через знищення об'єкту, що викликається)
 # capture (closure) - захоп локальної області 
 # класичний приклад утворення переліку функцій за 
 # допомогою циклу - функціх, що виводять свій номер(індекс) 

    funcs=[]
    for i in range(5):
      funcs.append(lambda:print(f"My index is: {i}"))

    funcs[2]() #My index is: 4
    funcs[0]() #My index is: 4
 #  чому всі функції виводять однаковий результат 4?
 # Python - є інтерпретатором і формує тіло функції 
 # без компіляції, просто текст: (print(f"My index is: {i}")) 
 # без підстановки (і) до рядка підстановка
 # відбувається саме у момент виконання/виклику функції, 
 # а на момен виклику цикл вже завершено, 
 # та (і) має значення останньої ітерації (4) 
 # [у js було б 5 через іншу організацію роботи циклів] 
 # така робота називається пізнім зв'язуванням 
 # [підстановка та етапі компіляції ( декларації) - раннє зв'язування]
    print("-------------------")

 # оболонка миттєвого виклику приймає параметр "х" і одразу 
 # викликається зі значенням x = j 
 # результатом IIFE є lambda в якійф звернення до "х", 
 # але "х" не буде доступний при виклику як параметр "зовнішньої" lambda
    funcs_2 = [(lambda x: lambda: print(f"My index is: {x}"))(j)
            for j in range(5)]
    funcs_2[2]() # My index is: 2
 # як висновок - захоп "х" внутрішньою lambda відбувається автоматично, 
 # додаткових інструкцій не треба/на відміну від С++ 
 # де це треба вказати прямо: [x]{cout<< "My index is" << x;}"))(j)


x = 10
lam2 = None
lam3 = None

def init_lam2():  #Чи можна з локальної області функції створити
   global lam2    #лямбду з доступом до глобальної області? - можна
   lam2 = lambda: print(f"Lambda 2: x = {x}")
   
def init_lam3(): #якщо існують дві змінні "х": локальна та глобальна
   global lam3   #то до якоїбуде звернення під час виклику  global lam3?
   x = 20        #(lam3 - глобальна, а "х" - два варіанти) локальний "х"
   lam3 = lambda: print(f"Lambda 3: x = {x}")
   lam3()        #Lambda 3: x = 20 - звернення до локальної змінної
   x = 30        #локальна область руйнується і створює capture для lam3
                 #в нього потрапряє х = 30, що буде у подальштх викликах


mean_arithmetic = lambda x: sum(x) / len(x)

mean_harmonic = lambda x: len(x) / sum(1 / xn for xn in x)

mean_geometric = lambda x: (prod(x)) ** (1 / len(x))


def prod(x):
    result = 1
    for xn in x:
        result *= xn
    return result


def min_strategy(algo: tuple, data: tuple | list) -> tuple[int, float]:
    min_index = 0
    min_value = algo[0](data)

    for i in range(1, len(algo)):
        value = algo[i](data)

        if value < min_value:
            min_value = value
            min_index = i

    return min_index, min_value


def main():
    # life_demo()
    # init_lam2() #Lambda 2: x = 10
    # lam2() 
    # init_lam3() #Lambda 3: x = 30 -- перемавага надається глобальній змінній + захоп
    # lam3()
 # прикладне використання функціональних виразів - патерн "стратегія" - 
 # вибір однієї з переліку стратегій(алгоритмів),
 # яка дає винятковий результат (частіше за все min чи max)
    x = (1,2,3,4,5,6,7,8)
    print("mean_arithmetic", mean_arithmetic(x))
    print("mean_harmonic", mean_harmonic(x))
    print("mean_geometric", mean_geometric(x))
    print(min_strategy((mean_arithmetic, mean_harmonic, mean_geometric), x))

if __name__ == '__main__':
    main()


