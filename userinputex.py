# validate user input exercise

#1) user is no more than 12 characters
#2) user must not contain spaces
#3)user must not contain digits

user_name=str(input("enter the user_name : "))
if len(user_name)>12:                                           #len()
    print("user name must be no more than 12 characters")
elif not user_name.find==-1:                                    #user_name.isspaces()
    print("user must not contain spaces")
elif not user_name.isalpha():                                   #user_name.isdigits()
    print("user must not contain digits")
else:
    print("user is not valid check it once")
    
    