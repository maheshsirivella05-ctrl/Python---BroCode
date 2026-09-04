#2d collections

a=["1","2","3","4"]
b=["0.1","0.2","0.3"]
c=[a,b]
print(c)
print(c[0][1])
for x in c:
    for y in x:
        print(y,end=" ")
        
    print()