# 1.) Write a function
def teacher_instruct():
    username = input("Enter your username: ")
    time = input("Enter the time: ")
    print(username + "," + " you should be in class by " + time + "pm" + "!")
    
teacher_instruct()

# 2.)
def check_info( username, age):
    username = input("Enter your username: ")
    age = int(input("Enter your age: "))
    if age < 30:
        print(username + "," + " you are too young to be making six figures.")
    else:
        print(username + "," + " you are old enough to make six figures!")

    #return age , username
check_info("Zainab", 30)

    