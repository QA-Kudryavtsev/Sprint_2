class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, rest_days, email=None):
        hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days):
        email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        return self.hours * self.hourly_payment
    
user1 = EmployeeSalary.get_hours('Sergey', rest_days=2)
print(user1.name)
print(user1.hours)
print(user1.salary())

user2 = EmployeeSalary.get_email('Andrey', hours=32, rest_days=3)
print(user2.email)
print(user2.salary())

EmployeeSalary.set_hourly_payment(500)

print(user1.salary())
print(user2.salary())