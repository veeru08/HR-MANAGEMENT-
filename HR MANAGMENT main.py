class Employee:
    def __init__(self, employee_id, name, base_salary, performance_metrics):
        self.employee_id = employee_id
        self.name = name
        self.base_salary = base_salary
        self.performance_metrics = performance_metrics
class HRManagementSystem:
    def __init__(self):
        self.employees = {}
    def create_employee(self, employee_id, name, base_salary, performance_metrics):
        self.employees[employee_id] = Employee(employee_id, name, base_salary, performance_metrics)
    def read_employee(self, employee_id):
        return self.employees.get(employee_id)
    def update_employee(self, employee_id, name=None, base_salary=None, performance_metrics=None):
        employee = self.employees.get(employee_id)
        if employee:
            if name:
                employee.name = name
            if base_salary:
                employee.base_salary = base_salary
            if performance_metrics:
                employee.performance_metrics = performance_metrics
    def delete_employee(self, employee_id):
        if employee_id in self.employees:
            del self.employees[employee_id]
    def calculate_salary(self, employee_id):
        employee = self.employees.get(employee_id)
        if employee:
            bonus = sum(employee.performance_metrics.values()) * 1000  
            return employee.base_salary + bonus
        return None
    def generate_performance_report(self, employee_id):
        employee = self.employees.get(employee_id)
        if employee:
            report = f"Performance Report for {employee.name} (ID: {employee_id}):\n"
            for metric, value in employee.performance_metrics.items():
                report += f"{metric}: {value}\n"
            return report
        return None
hrms = HRManagementSystem()
hrms.create_employee("E001", "John Doe", 50000, {"productivity": 8, "quality": 9, "teamwork": 8})
print(hrms.calculate_salary("E001"))  
print(hrms.generate_performance_report("E001")) 