class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
        self.attendance = [] 

    def mark_attendance(self, status):
        if status.upper() in ['P', 'A']:
            self.attendance.append(status.upper())
        else:
            print("Invalid input! Use 'P' for Present or 'A' for Absent.")

    def total_working_days(self):
        return len(self.attendance)

    def days_present(self):
        return self.attendance.count('P')

    def attendance_percentage(self):
        total_days = self.total_working_days()
        if total_days == 0:
            return 0
        return (self.days_present() / total_days) * 100

    def display_details(self):
        print("\n--- Employee Attendance Report ---")
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.emp_id}")
        print(f"Total Working Days: {self.total_working_days()}")
        print(f"Days Present: {self.days_present()}")
        print(f"Attendance Percentage: {self.attendance_percentage():.2f}%")
        print("----------------------------------")



name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")

employee = Employee(name, emp_id)

num_days = int(input("Enter number of working days: "))

for i in range(num_days):
    status = input(f"Day {i+1} attendance (P/A): ")
    employee.mark_attendance(status)

employee.display_details()