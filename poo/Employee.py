from poo.Person import Person

class Employee(Person):
    def __init__(self, name, age, role):
        super().__init__(name, age)
        self.role = role

    def description(self):
        return f'{self.name} Im working as {self.role}.'

#juan= Employee('Juan', 20, 'Ingeniera')
#print(juan.greet())
#print(juan.work())