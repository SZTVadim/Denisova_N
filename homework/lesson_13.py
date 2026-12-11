from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass


class Dog(Animal):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"{self.name} говорит: Гав-гав!")


class Cat(Animal):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"{self.name} говорит: Мяу!")


class Zoo:
    def __init__(self, name):
        self.name = name
        self.__animals = []

    def add_animal(self, animal):
        self.__animals.append(animal)

    def get_animals_count(self):
        return len(self.__animals)

    def get_animals(self):
        return self.__animals


def animal_sound(animal):
    animal.make_sound()

# Полиморфизм — это когда мы используем один метод для разных животных,
# но каждое животное издаёт свой звук.


dog1 = Dog("Бобик", 3)
dog2 = Dog("Шарик", 5)
cat1 = Cat("Мурка", 2)
zoo = Zoo("Городской зоопарк")

zoo.add_animal(dog1)
zoo.add_animal(dog2)
zoo.add_animal(cat1)
print(zoo.get_animals_count())

for animal in zoo.get_animals():
    animal_sound(animal)

Animal()

# Animal нельзя создать напрямую, потому что это абстрактный класс.
# Он содержит правило, что каждый класс, который его наследует,
# должен реализовать метод make_sound()
