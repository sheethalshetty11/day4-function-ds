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


def main():
    employees = store_employees()

    print("\nEmployee Details:")
    print(employees)


main()