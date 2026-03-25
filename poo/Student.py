from poo.Person import Person

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def description(self):   # Overriding describe method
        return f'Estudiante: {self.name}, Edad: {self.age}, Curso: {self.course}'



