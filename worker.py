name = input("Enter Employee Name: ")
daily_wage = float(input("Enter Daily Wage: "))
working_days = int(input("Enter Number of Working Days: "))

total_wages = daily_wage * working_days
total_wages = total_wages + 200

print("\nWorker Payment Details")
print("Employee Name:", name)
print("Daily Wage: Rs.", daily_wage)
print("Working Days:", working_days)
print("Total Wages with Bonus: Rs.", total_wages)