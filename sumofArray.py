#Write a python program to find the summ of an array
def sum_array():
    arrayList = [2, 4, 5, 9, 11, 13, 16]
    total = 0
    for num in arrayList:
        total += num 
        #return total

    print("The sum of the array is: ", total)

sum_array()