from poo.Person import Person


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def description(self):   # Overriding describe method
        return f'Profesor: {self.name}, Edad: {self.age}, Subject: {self.subject}'