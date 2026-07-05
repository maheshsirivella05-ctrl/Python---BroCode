#if condition examples
# normal 
'''
a= input("are you serious y/n : ")
if a=="y":
    print("of course i am serious")
else:
    print("may be i am serious....")
    
    '''
    
 #   calculator program
 
'''
operator=input("enter the operator : ")
num1=int(input("enter the first number : "))
num2=int(input("enter the second number : "))
 
if operator == "+":
     print(f"the sum of {num1} and {num2}")
     result=num1+num2
     print(f"the result is : {result}")
elif operator =="-":
     print(f"the subtraction of {num1} and {num2}")
     result=num1-num2
     print(f"the result is : {result}")
elif operator =="*":
     print(f"the multiple is {num1} and {num}")
     result=num1*num2
     print(f"the result is : {result}")  
elif operator =="/":
     print(f"the division is {num1} and {num2}")
     result=num1/num2
     print(f"the result is : {result}") 
else:
    print("invalid number")


'''
"""   
   
#  example 2   
# weight  convertor  program 

weight =float(input("enter the weight of the object : "))
unit = str(input("enter the unit of the weight (K or L) :"))
if unit.upper()=='K':
    a=weight*2.205
    print(f"weight of the object in pounds is :{a}")
elif unit.upper()=="L":
    b=weight/2.205
    print(f"weight of the object in kilogram is :{b}")
else:
    print("invalid number ")
     
"""     
 
 
 """
 
     
# 3rd example 

#temperature conversion program 

unit=str(input("enter the units of your health (C or F) : "))
temperature=float(input("enter the temperature of the health : "))

if unit=="C":
    temperture=(9*temperature)/5+32
    print(f"the temperature of the health in farenheit is : {temperature}")
    
elif unit=="F":
    temperature =(temperature -32)*5/9
    print(f"the temperature of the health in celsius is : {temperature}")
    
else:
    print("invalid number")
    
    
"""    




