# 1. Make a list of party invites
guests = ["Sam", "Cindy", "Tom", "Blake", "Sandy", "Ashley"]

# 2. Print the list of Part Invites
print("Party Invites: " + str(guests))

#3. Remove two people from the list
removednum1 = guests.pop(1)
removednum2 = guests.pop(2)
print("Updated Party Invites: " + str(guests))

#4. Print the people removed
print("People removed were: " + removednum1 + ", " + removednum2)

#5. Send a message explaining why the two people were removed
print("Apologies, " + removednum1 + " and " + removednum2 + ", you have been removed due to limited space.")

#6. Now you have a bigger venue that can accommodate an extra 7 people, add the extra people to the list.
extraGuest = ["John", "Mary", "Linda","Sarah", "Karen", "Emily", "Amy"]
guests.extend(extraGuest)
print("New Party Invites: " + str(guests))

# 7. Send an invite to those 7 people using their names
for name in extraGuest:
    print("Hello " + name + ", you have been invited to the party!")