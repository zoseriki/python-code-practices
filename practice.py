#print('Press "Enter"')
#print('I\'m Fine')
#print("I\'m Fine")

def montly_salary():
    hourly_wage = 10
    num_days = int(input("Enter the number of days in the month: "))
    if num_days < 28:
        print("Enter a valid number of days")
    elif num_days > 31:
        print("Days can only be between 28 and 30 ")
    else:
        one_day = hourly_wage * 8
        salary = one_day * num_days
        print("My Salary is "  + "$" + str(salary))
       
montly_salary()

#Using List
def calculate_salary():
    hourly_wage = 10
    num_days = int(input("Enter the number of days in the month: "))
    daysList = [28, 29, 30, 31]
    if num_days < daysList:
        print("Enter a valid number of days")
    elif num_days > daysList:
        print("Days can only be between 28 and 31 ")
    else:
        one_day = hourly_wage * 8
        salary = one_day * num_days
        print("My Salary is "  + "$" + str(salary))

    
calculate_salary()
