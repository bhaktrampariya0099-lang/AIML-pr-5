
persons = []
employees = []
managers = []
developers = []


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Person Details:")
        print("Name:", self.name)
        print("Age:", self.age)


class Employee:

    def __init__(self, name="", age=0, employee_id=None, salary=0):
        self.name = name
        self.age = age
        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary cannot be negative.")

    def display(self):
        print("Employee Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.get_employee_id())
        print("Salary: ${:.1f}".format(self.get_salary()))

    def __del__(self):
        pass


class Manager(Employee):

    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        print("Manager Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.get_employee_id())
        print("Salary: ${:.1f}".format(self.get_salary()))
        print("Department:", self.department)


class Developer(Employee):

    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("Developer Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.get_employee_id())
        print("Salary: ${:.1f}".format(self.get_salary()))
        print("Programming Language:", self.programming_language)


def show_details():

    print("Choose details to show:")
    print("1. Person")
    print("2. Employee")
    print("3. Manager")
    print("4. Developer")

    choice = input("Enter your choice: ")

    if choice == "1":
        if persons:
            for person in persons:
                person.display()
        else:
            print("No Person data available.")

    elif choice == "2":
        if employees:
            for employee in employees:
                employee.display()
        else:
            print("No Employee data available.")

    elif choice == "3":
        if managers:
            for manager in managers:
                manager.display()
        else:
            print("No Manager data available.")

    elif choice == "4":
        if developers:
            for developer in developers:
                developer.display()
        else:
            print("No Developer data available.")

    else:
        print("Invalid choice!")


def main():

    print("--- Python OOP Project: Employee Management System ---")

    print("Manager is subclass of Employee:",
          issubclass(Manager, Employee))

    print("Developer is subclass of Employee:",
          issubclass(Developer, Employee))

    while True:

        print("Choose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Create a Developer")
        print("5. Show Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            person = Person(name, age)
            persons.append(person)

            print("Person created with name:",
                  person.name, "and age:", person.age, ".")

        elif choice == "2":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            employee = Employee(name, age, employee_id, salary)
            employees.append(employee)

            print("Employee created with name:",
                  name, ", age:", age,
                  ", ID:", employee_id,
                  ", and salary: ${:.1f}.".format(salary))

        elif choice == "3":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            manager = Manager(name, age, employee_id,
                              salary, department)
            managers.append(manager)

            print("Manager created with name:",
                  name, ", age:", age,
                  ", ID:", employee_id,
                  ", salary: ${:.1f}".format(salary),
                  ", and department:", department, ".")

        elif choice == "4":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            language = input("Enter Programming Language: ")

            developer = Developer(name, age, employee_id,
                                  salary, language)
            developers.append(developer)

            print("Developer created with name:",
                  name, ", age:", age,
                  ", ID:", employee_id,
                  ", salary: ${:.1f}".format(salary),
                  ", and programming language:", language, ".")

        elif choice == "5":
            show_details()

        elif choice == "6":
            print()

            print("Exiting the system. All resources have been freed.")
            print()
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")

        print("--- Choose another operation ---")


if __name__ == "__main__":
    main()