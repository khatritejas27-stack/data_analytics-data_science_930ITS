# Level 4: Challenging (16–20)
### Q16. Pattern Printing Using Nested Loops
"""
Print the following pattern:

    *
    * *
    * * *
    * * * *
    * * * * *

Then print the reverse pattern:

    * * * * *
    * * * *
    * * *
    * *
    *

a=int(input("enter number: "))
for i in range(a):
 for j in range(a):
  if j<=i:
   print("*",end='')
  else:
   print("",end="")    
 print()    


     
b=int(input("enter number: "))

for i in range(b):
 for j in range(b):
  if j>=i:
   print("*",end='')
  else:
   print("",end="")    
 print()    

"""


### Q17. Number Pattern Generator

"""Print the following pattern:

    1
    1 2
    1 2 3
    1 2 3 4
    1 2 3 4 5

Then print:

    1
    2 2
    3 3 3
    4 4 4 4
    5 5 5 5 5
#a=int(input("enter number: "))
for i in range(6):
 for j in range(1,i+1):
  print(j,end="")    
 print()    

for a in range(6):
 for b in range(1,1+a):
  print(a,end="")    
 print()    
"""

#Q18. Find the Second Largest Number
"""- Take 10 numbers from the user.
- Find the largest number.
- Find the second-largest distinct number.
- Do not use sort() or max().
- Display both numbers.
num=[10,20,30,40,50,60,70,80,90,100]
large=None
slarge=None
for i in num:
 if large is None or i>large:
    slarge=large
    large=i
 elif i!= large and(slarge is None or i>slarge):
    slarge=i

print("largest",large)
print("second largest",slarge)
"""


#Q19. Shopping Billing System
"""Create a shopping billing system with the following requirements:
- Display a menu of 5 products with their prices.
- Allow customers to select products repeatedly.
- Ask for product quantity.
- Calculate the total price.
- Apply discounts based on the total bill:

| Total Bill | Discount |
|---|---|
| Below ₹1,000 | No discount |
| ₹1,000–₹4,999 | 5% |
| ₹5,000–₹9,999 | 10% |
| ₹10,000 or above | 20% |

- Display the final bill after discount.
- Allow the customer to exit the shopping system.
"""
# Menu of 5 products: {ID: (Name, Price)}
menu = {
    1: ("Wireless Mouse", 25.00),
    2: ("Mechanical Keyboard", 75.00),
    3: ("USB-C Hub", 40.00),
    4: ("Laptop Stand", 30.00),
    5: ("Webcam HD", 60.00)
}

cart = []
subtotal = 0.0

# 1. Display the menu
print("=== WELCOME TO THE TECH STORE ===")
print(f"{'ID':<4} {'Product':<22} {'Price':>8}")
print("-" * 36)
for item_id, (name, price) in menu.items():
    print(f"{item_id:<4} {name:<22} ${price:>7.2f}")
print("-" * 36)

# 2. Allow customers to select products repeatedly
while True:
    choice = input("\nEnter Product ID to add to cart (or '0' to checkout): ").strip()

    if choice == '0':
        break

    if not choice.isdigit() or int(choice) not in menu:
        print("Invalid selection. Please enter a valid Product ID (1-5) or 0 to finish.")
        continue

    item_id = int(choice)
    product_name, price = menu[item_id]

    # 3. Ask for product quantity
    while True:
        qty_input = input(f"Enter quantity for {product_name}: ").strip()
        if qty_input.isdigit() and int(qty_input) > 0:
            quantity = int(qty_input)
            break
        print("Please enter a valid positive number for quantity.")

    item_total = price * quantity
    subtotal += item_total
    cart.append((product_name, quantity, price, item_total))
    print(f"Added {quantity}x {product_name} (${item_total:.2f}) to cart.")

# 4 & 5. Calculate total price, apply discounts, and print receipt
if not cart:
    print("\nYour cart is empty. Thank you for visiting!")
else:
    if subtotal >= 200:
        discount_rate = 0.15  # 15% discount for bills $200+
    elif subtotal >= 100:
        discount_rate = 0.10  # 10% discount for bills $100 - $199.99
    elif subtotal >= 50:
        discount_rate = 0.05  # 5% discount for bills $50 - $99.99
    else:
        discount_rate = 0.00  # No discount under $50

    discount_amount = subtotal * discount_rate
    final_total = subtotal - discount_amount

    # Print Final Receipt
    print("\n" + "=" * 44)
    print("               FINAL RECEIPT")
    print("=" * 44)
    print(f"{'Item':<20} {'Qty':>4} {'Price':>8} {'Total':>9}")
    print("-" * 44)
    for name, qty, price, item_total in cart:
        print(f"{name:<20} {qty:>4} ${price:>7.2f} ${item_total:>8.2f}")
    print("-" * 44)
    print(f"{'Subtotal:':<34} ${subtotal:>8.2f}")
    print(f"{f'Discount ({int(discount_rate * 100)}%):':<34} -${discount_amount:>7.2f}")
    print("=" * 44)
    print(f"{'FINAL TOTAL:':<34} ${final_total:>8.2f}")
    print("=" * 44)

## Q20. Mini Bank Management System
"""
Build a menu-driven banking application using loops and conditionals.

Requirements:
1. Create an account with an initial balance.
2. Deposit money.
3. Withdraw money.
4. Check account balance.
5. Display transaction history (amount and transaction type).
6. Prevent withdrawal if the balance is insufficient.
7. Exit the application.

Additional conditions:
- Keep displaying the menu until the user exits.
- Reject invalid menu choices.
- Do not allow negative deposit or withdrawal amounts.
"""
