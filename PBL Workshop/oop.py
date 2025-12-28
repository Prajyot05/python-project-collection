from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

    def eat(self):
        print("Eating sugar...")


class Dog(Animal):
    def poop(self):
        print("Oops")

    # def speak():
    #     print("Bark Bark")

a = Dog()