# Задание 1.


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def get_info(self):
        return f"'{self.title}' автор {self.author}, {self.pages} стр."

    def is_long(self):
        return self.pages > 300


book_1 = Book("Вино из одуванчиков", "Рэй Брэдбери", 252)
book_2 = Book("Хроники заводной птицы", "Харуки Мураками", 511)
book_3 = Book("Атлант расправил плечи", "Айн Рэнд", 1130)
print(book_1.get_info())
print(book_2.get_info())
print(book_3.get_info())


# Задание 2.


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            return True
        else:
            print("Недостаточно средств")
            return False

    def get_balance(self):
        return self.balance


bank_account = BankAccount("Jon Doy", 500)
bank_account.deposit(300)
bank_account.withdraw(450)
print(bank_account.get_balance())
bank_account.withdraw(500)
print(bank_account.get_balance())
