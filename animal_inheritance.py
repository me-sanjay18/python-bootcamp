# Assignment - Animal Inheritance


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name, "makes a sound")


class Dog(Animal):
    def speak(self):
        print(self.name, "says Woof!")


class Cat(Animal):
    def speak(self):
        print(self.name, "says Meow!")


# Put one of each in a list and loop through it
animals = [Animal("Buddy"), Dog("Rex"), Cat("Whiskers")]

for animal in animals:
    animal.speak()
