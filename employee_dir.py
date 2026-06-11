class employee:
    id = 0
    def __init__(self, first_name, last_name, dob, job_title, department, rate, salary=False):
        self.first_name = first_name
        self.last_name = last_name
        self.dob = dob
        self.job_title = job_title
        self.department = department
        self.rate = rate 
        self.salary = salary
        self.id = employee.id
        employee.id += 1
        
    def add(self, first_name, last_name, dob, job_title, department, rate, salary=False):
        self.first_name = input("First name: ")
        self.last_name = input("Last name: ")
        self.dob = input("DOB: ")
        self.job_title = input("Job title: ")
        self.department = input("Department: ")
        self.rate = input("Pay rate: ")
        new_employee = employee(first_name, last_name, dob, job_title, department, rate)
        return new_employee
        
    def change_name(self, first_name, last_name):
        self.first_name = input("First name: ")
        self.last_name = input("Last name: ")
        
    def change_dob(self, dob):
        self.dob = input("DOB: ")
    
    def change_job(self, job_title):
        self.job_title = input("Job title: ")
        
    def change_department(self, department):
        self.department = input("Department: ")
        
    def change_rate(self, rate):
        self.rate = input("Pay rate: ")
        
    def change2salary(self, salary=True):
        print("Employee switched to salary")
        
    def print_employee(self):
        print(f"First name: {self.first_name}\nLast name: {self.last_name}\nDate of birth: {self.dob}\nJob title: {self.job_title}\nDepartment: {self.department}\nPay rate: {self.rate}\nSalary: {self.salary}\nID #{self.id}")
