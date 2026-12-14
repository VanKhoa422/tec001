class Employee:
    total_employees=0
    def __init__(self, first_name, last_name):
        Employee.total_employees=Employee.total_employees+1
        self.employee_number=Employee.total_employees
        self.first_name=first_name
        self.last_name=last_name
    def print_information(self):
        print(f"{self.employee_number}:{self.first_name}{self.last_name}")
class HourlyPaid(Employee):
    def __init__(self, first_name, last_name, hourly_pay):
        self.hourly_pay=hourly_pay
        super().__init__(first_name, last_name)
    def print_information(self):
        super().print_information()
        print(f"Hourly pay: {self.hourly_pay}")
nv1=Employee("Anh", "Nguyen")
print(nv1.employee_number)
nv1.print_information()
nv2=HourlyPaid("Be", "Nguyen", 1000)
print(nv2.employee_number)
nv2.print_information()