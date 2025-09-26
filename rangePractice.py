hourly_wage = 10
num_days = int(input("Enter the number of days in the month: "))
daysRange = (28, 29, 30, 31)
if num_days in daysRange:
    one_day = hourly_wage * 8
    salary = one_day * num_days
    print("My Salary is "  + "$" + str(salary))
else: 
    print("Please Enter a valid number of days:")