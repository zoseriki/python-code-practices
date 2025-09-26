Menu = {'meal_1':'Spaghetti', 'meal_2':'Fries', 'meal_3':'Cheeseburger', 'meal_4':'Lasagna', 'meal_5':'Soup'}
Price_list = {}
Price_list['Spaghetti'] = 10
Price_list['Fries'] = 5
Price_list['Cheeseburger'] = 8
Price_list['Lasagna'] = 12
Price_list['Soup'] = 5

print(Price_list)

nums = [1,35,12,24,31,51,70,100]
 
def count(numbers):
    numbers = sorted(numbers)
    tot = 0
    
    while numbers[tot] < 20:
        tot += 1
    return tot
 
print(count(nums))
