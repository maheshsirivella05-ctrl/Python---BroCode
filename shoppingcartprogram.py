#shopping cart program

foods=[]
prices=[]
total=0

while True:
    food=input("enter the food name:")
    if food=="q":
        break
    else:
        price =float(input("enter the price of food:"))
        foods.append(food)
        prices.append(price)
print("-----your cart-----")

print("your order foods are :",end=" ")
for food in foods:
    print(food,end=" ")

for price in prices:
    
    total+=price
    print()
print(f"total price of foods:{total}")