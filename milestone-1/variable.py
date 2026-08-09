OVERTIME_THRESHOLD = 40
OVERTIME_MULTIPLIER = 1.5

employee_name = "Jovedel"
hours_worked = 60
hourly_rate = 100

overtime_hours = hours_worked - OVERTIME_THRESHOLD
overtime_pay = overtime_hours * hourly_rate * OVERTIME_MULTIPLIER

print(employee_name)
print(overtime_hours)
print(overtime_pay)

OVERTIME_MULTIPLIER = 2.0
overtime_pay = overtime_hours * hourly_rate * OVERTIME_MULTIPLIER

print(employee_name)
print(overtime_hours)
print(overtime_pay)

# how to named the variables like to feels if it's constant or nor