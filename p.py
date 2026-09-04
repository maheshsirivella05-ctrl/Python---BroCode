#compound intrest calculator

principle =0
rate =0
time =0
while True:
 principle=float(input("enter the principle value:"))
 if principle <0:
   print(f"check the entre value")
 else :
      break
while True :
    rate=float(input("enter the rate value:"))
    if rate < 0:
        print(f"check the rate value")
    else :
        break
while True :
    time=float(input("enter the time value:"))
    if time < 0:
        print(f"check the time value")
    else :
        break
    
a=int(principle * (1 + rate / 100) ** time)
print(f"total amount of compound interest: {a}")
    