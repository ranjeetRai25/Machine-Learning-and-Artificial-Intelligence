from abc import ABC, abstractmethod

class Animal(ABC):   
    @abstractmethod
    def make_sound(self):  # abstract method
        pass

class Lion(Animal):
    def make_sound(self):
        print("Roar!")

class Cow(Animal):
    def make_sound(self):
        print("moo")

class Cat(Animal):
    def make_sound(self):
        print("meow")

lion = Lion()
lion.make_sound()

cow = Cow()
cow.make_sound()

cat = Cat()
cat.make_sound()

