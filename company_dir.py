import json
import time
import employee_dir

class directory:
    def __init__(self):
        self.employee_list = []
    
    def create_employee(self):
        new_employee = employee_dir.employee.add()
        return new_employee

    def add2list(self, new_employee):
        self.employee_list.append(new_employee)
        return self.employee_list

    def print_dir(self):
        for employee in self.employee_list:
            print("Printing employee info.")
            time.sleep(1)  # Simulate delay for better readability
            print("Printing employee info..")
            time.sleep(1)  # Simulate delay for better readability
            print("Printing employee info...")
            time.sleep(1)  # Simulate delay for better readability
            print(f"First name: {employee.first_name}\nLast name: {employee.last_name}\nDate of birth: {employee.dob}\nJob title: {employee.job_title}\nDepartment: {employee.department}\nPay rate: {employee.rate}\nSalary: {employee.salary}\nID #{employee.id}")

    def save(self):
        print("Saving directory...")
        with open("employee_directory.json", "w") as f:
            json.dump(self.employee_list, f, default=lambda o: o.__dict__, indent=4)
        print("Directory saved to employee_directory.json")
        
    def load(self):
        print("Loading directory...")
        with open("employee_directory.json", "r") as f:
            data = json.load(f)
            for emp_data in data:
                emp = employee_dir.add_employee(**emp_data)
                self.add2list(emp)
        print("Directory loaded from employee_directory.json")
        
    def encrypt(self):
        print("Encrypting directory...")
        encrypted_data = json.dumps(self.employee_list, default=lambda o: o.__dict__).encode("utf-8")
        encrypted_data = encrypted_data[:32] + b"ENCRYPTED" + encrypted_data[32:]  # Simple encryption by adding a marker
        encrypted_data = encrypted_data[::-1]  # Reverse the data for added obfuscation
        encrypted_data = encrypted_data.replace(b"add_employee", b"emp")  # Replace class name for obfuscation
        key = b'secretkey11931818'  # complicate the key to make it more secure
        encrypted_data = bytes(a ^ b for a, b in zip(encrypted_data, key * (len(encrypted_data) // len(key) + 1)))  # XOR encryption
        with open("employee_directory.enc", "wb") as f:
            f.write(encrypted_data)
        print("Directory encrypted.")
        
    def decrypt(self):
        print("Decrypting directory...")
        with open("employee_directory.enc", "rb") as f:
            encrypted_data = f.read()
        key = b'secretkey11931818'  # Same key used for encryption
        decrypted_data = bytes(a ^ b for a, b in zip(encrypted_data, key * (len(encrypted_data) // len(key) + 1)))  # XOR decryption
        decrypted_data = decrypted_data[::-1]  # Reverse the data back to original order
        decrypted_data = decrypted_data.replace(b"emp", b"add_employee")  # Replace class name back to original
        with open("employee_directory.json", "w") as f:
            json.dump(json.loads(decrypted_data.decode("utf-8")), f, indent=4)
        print("Directory decrypted.")
        
    def delete_employee(self, emp_id):
        for employee in self.employee_list:
            if employee.id == emp_id:
                self.employee_list.remove(employee)
                print(f"Employee with ID #{emp_id} has been deleted.")
                return
        print(f"No employee found with ID #{emp_id}.")
            
    def update_employee(self, emp_id):
        for employee in self.employee_list:
            if employee.id == emp_id:
                print(f"Updating employee with ID #{emp_id}.")
                employee.change_name(employee.first_name, employee.last_name)
                employee.change_dob(employee.dob)
                employee.change_job(employee.job_title)
                employee.change_department(employee.department)
                employee.change_rate(employee.rate)
                print(f"Employee with ID #{emp_id} has been updated.")
                return
        print(f"No employee found with ID #{emp_id}.")
    