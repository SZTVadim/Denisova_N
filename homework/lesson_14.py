def log_execution(func):
    def wrapper(*args, **kwargs):
        print("Функция запущена")
        func(*args, **kwargs)
        print("Функция завершена")
    return wrapper


@log_execution
def calculate_sum(a, b):
    print(a + b)
    return a + b  # указала потому что в задании указано "возвращает"


calculate_sum(3, 5)


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__price = 0

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            print("Ошибка: цена не может быть отрицательной!")
        elif value > 10000:
            print("Ошибка: максимальная цена 10000 рублей!")
        else:
            self.__price = value

    @classmethod
    def create_from_string(cls, name_string):
        title, author = name_string.split("|")
        return cls(title, author)

    def get_info(self):
        return (f"Книга '{self.title}' "
                f"автор {self.author}, "
                f"цена {self.price} руб.")


book1 = Book("1984", "Оруэлл")
book2 = Book.create_from_string("Мастер и Маргарита|Булгаков")
book1.price = 500
book2.price = 750
book1.price = -100
book1.price = 15000
print(book1.get_info())
print(book2.get_info())
