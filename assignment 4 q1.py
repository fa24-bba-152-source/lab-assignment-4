class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount

    def info(self):
        return f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}"
    
class Manager(Employee):
    def __init__(self, name, age, salary, department):
        super().__init__(name, age, salary)
        self.department = department

    def assign_task(self, task):
        return f"Manager {self.name} assigned task: {task}"

emp1 = Employee("Ali", 25, 50000)
emp2 = Employee("Sara", 28, 55000)
mgr = Manager("Kamran", 35, 90000, "IT Department")

emp1.give_raise(5000)
emp2.give_raise(3000)

print(emp1.info())
print(emp2.info())

print(mgr.info())
print(mgr.assign_task("Complete project report"))
