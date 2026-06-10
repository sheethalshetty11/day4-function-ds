def store_employees():
    employees = {}

    n = int(input("Enter number of employees: "))

    for i in range(n):
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")
        salary = input("Salary: ")

        employees[emp_id] = {
            "Name": name,
            "Department": department,
            "Salary": salary
        }

    return employees


def search_employee(employees, emp_id):
    if emp_id in employees:
        print("\nEmployee Found:")
        print(employees[emp_id])
    else:
        print("\nEmployee ID not found")


def main():
    employees = store_employees()

    emp_id = input("\nEnter Employee ID to search: ")

    search_employee(employees, emp_id)


main()