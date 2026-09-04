#for loop is equal to ove r astring ,range ,sequence etc.,
#it is iterates a block of a code and fixed no .of times
"""
for i in range(1,11):
    print(i)
    
for mahesh in range(1,12):
    print(mahesh)
"""    
print("rank",end=" ")

for mahesh in range(1,12):
    if mahesh==2:
        break
    else:
        print(mahesh)

print("odd numbers are :",end=" ")
for mahesh in range(1,12):
    if mahesh%2==0:
        continue
    else :
        print(mahesh,end=" ")
        