#while loop examples


"""
user_name=str(input("entre your name : "))
while False:
    print(f"name is not matching check once ")
    user_name=str(input("entre your name : "))
print(f"hello!,{user_name}")


"""
"""    
age=int(input("enter your age : "))
while False:
    print(f"not valid")
    age = int(input("enter your age : "))
age+=10
print(f"your age is : {age}")


"""
"""

food=str(input("enter the food name :"))
while not food=="no":
    print(f"your {food} is ready and wait for 5 minutes")
    food=str(input("enter the food name :"))
print("have a nice day")


"""
"""
num =int(input("enter the number : "))
while num<1 or num>100 :
    print("number is not in range")
    num = int(input("enter the number : "))
print(f"the number is in range : {num}")


"""