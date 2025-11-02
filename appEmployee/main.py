from classes.ClassEmployee import Employee

if __name__ == '__main__':
    employees_data = [
        ['Иван', 'Иванов', '+375(29)1234567'],
        ['Петр', 'Петров', '+375(29)7654321'],
        ['Дмитрий', 'Дмитриев', '+375(29)9876543'],
    ]
    employees_objects = []

    for employee_data in employees_data:
        name, surname, phone = employee_data
        employees_objects.append(Employee(name, surname, phone))

    emp1, emp2, emp3 = employees_objects
    print(emp1.name)
    print(emp2.name)
    print(emp3.name)
    print(emp1.obtain_salary(80000))
    print(len(Employee.get_employee_list()))
    print(emp1.fire_employee())
    print(len(Employee.get_employee_list()))
    print(Employee.get_employee_list()[0].name)
    Employee.display_employees_data()
