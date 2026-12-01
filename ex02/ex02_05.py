hours = float(input("Enter number of hours: "))
wagePerHour = float(input("Enter the wage per hour: "))
standardHours = 44
overtime = max(0, hours - standardHours)
salary = wagePerHour*(standardHours + overtime*1.5)
print("Salary = ", salary)