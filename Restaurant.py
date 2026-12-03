print("Welcome to python bites! Please see our menu below.")

print("Veggie Burger- 5.99 dollars")

print("Chicken Burger - 6.7 dollars")

print("Beef Burger - 7 dollars")

print("Margherita - 11 dollars")

print("Chicken pizza = 13 dollars")

Veggie_Burger_price = 5.99 

Chicken_Burger_price = 6.70

Beef_Burger_price = 7.00 

Margherita_price = 11.00

Chicken_pizza_price = 13.00


choice = input("What would you like do order?: ")

if choice == "Veggie Burger":
       price = Veggie_Burger_price
   
elif choice == "Chicken Burger":
         price = Chicken_Burger_price

elif choice =="Beef Burger":
         price = Beef_Burger_price
           
  
elif choice == "Margherita":
         price = Margherita_price

elif choice == "Chicken pizza":
          price = Chicken_pizza_price
           
else:
    print("Sorry, that item is not on the menu!")
    price = None


if price is not None:

  while True:

      choice = input("What would you like do order?: ")

     try:
      quantity = int(input("How many would you like?: "))

      if quantity <= 0:
        print("Please enter a quantity greater than zero")

      else:

           break

     except ValueError:
           print("Enter a valid whole number")

if quantity > 0:
  total = quantity * price
  print(f"Your total bill is {total:.2f}")
 
