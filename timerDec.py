import time

def timer_dec(func):        #Создаем декоратор и принимаем фунецию
    def wrapper(*args, **kwargs):       #Принимаем значения функции
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()

        print(f"Функция {func.__name__} выполнилась за {end - start:.6f} секунд")
        return res
    return wrapper

@timer_dec
def example_function(numbers):
    _ = [number for number in range(1, numbers + 1) if number % 2 == 0]
    return 'Готово'

# Вызов функции для теста
result = example_function(10_000_000)
print(result)