class Employee:
    __employee_list = []

    def __init__(self, name, surname, phone):
        self.__name = name
        self.__surname = surname
        self.__phone = phone
        Employee.__employee_list.append(self)

    @classmethod
    def get_employee_list(cls):
        return cls.__employee_list

    @property
    def name(self):
        return self.__name

    @property
    def surname(self):
        return self.__surname

    @property
    def phone(self):
        return self.__phone

    @surname.setter
    def surname(self, surname):
        if not isinstance(surname, str):
            raise ValueError("Ошибка: Неверный тип данных.")
        if not surname.replace(' ', '').isalpha():
            raise ValueError("Ошибка: Допустимы только буквы.")
        self.__surname = surname

    def obtain_salary(self, salary):
        return f'Работник {self.name} {self.surname}, получил зарплату {salary}'

    @classmethod
    def display_employees_data(cls):
        employees = cls.get_employee_list()
        if employees:
            for employee in employees:
                print(employee.name, employee.surname, employee.phone)
            return True
        print(f'У вас нет сотрудников')
        return False

    def fire_employee(self):
        if self in Employee.get_employee_list():
            Employee.get_employee_list().remove(self)
            return f'Сотрудник {self.name} {self.surname} был уволен'
        return f'Сотрудника {self.name} {self.surname} уже уволили'
