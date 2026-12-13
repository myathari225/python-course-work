class employee:
    def __init__(self, name, ID, salary, project):
        self.name = name
        self.ID = ID
        self._project = project
        self.__salary =salary
    def emp_details(self):
        print(f"employee name is{self.name},id is {self.ID},and working on {self._project}")
    def emp_salary(self):
        return self.__salary
employee1=employee("jamuna",101,10000,"python")
print(employee1.name)
employee1.name="mj"
print(employee1.name)
# we can't access or modify private attribute
print(employee1.emp_salary())
employee1.__salary=20000
print(employee1.emp_salary())
#print(employee1.ID)
#print(employee1._project)
#print(employee1.__salary)
#print(employee1.emp_salary())