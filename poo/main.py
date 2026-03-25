# Crear instancias de Estudiante y Profesor
from poo.Employee import Employee
from poo.Person import Person
from poo.Student import Student
from poo.Teacher import Teacher

juan = Student('Juan', 20, 'Matemáticas')
ana = Teacher('Ana', 45, 'Física')
pedro = Employee('Pedro', 48, 'Ingeniero')
julia = Person('Julia', 33)

# Usar polimorfismo
persons = [juan, ana, pedro, julia]
for person in persons:
    print(person.description())