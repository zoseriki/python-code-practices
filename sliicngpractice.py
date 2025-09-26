#Numbers = [15, 40, 50, 100, 115, 140]
#print(Numbers.index(40))

#Numbers = [15, 40, 50, 100, 115, 140]
#Numbers.sort(reverse = True)
#print(Numbers)

def rectangle_info(l, w):
    area = l * w
    p = 2 * l + 2 * w
    #print("Area and Perimeter are:")
    return(area, p)
    
print("Area and Perimeter are:", rectangle_info(2, 10))
