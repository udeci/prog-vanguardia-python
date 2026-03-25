from abc import ABC, abstractmethod

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'Name: {self.name}, Age: {self.age}'

    def greet(self):
        return f'{self.name} Im working as {self.role}.'

    @abstractmethod
    def description(self, detail=None): # simulamos sobrecarga
        if detail == 'full':
            return f'Name: {self.name}, Age: {self.age}, Detail: Full'
        else:
            return f'Name: {self.name}, Age: {self.age}'

