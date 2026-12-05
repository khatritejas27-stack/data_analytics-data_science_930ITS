"""Level 4: Real-World Conditional Problems
Task 16: Simple Calculator
Write a Python program that accepts two numbers and an operator (+, -, *, /).
Perform the calculation based on the operator.
Conditions:
Handle addition.
Handle subtraction.
Handle multiplication.
Handle division.
Check for division by zero.
Display an invalid operator message for unsupported operators.
a=int(input("enter first number :"))
b=int(input("enter second number :"))
o=input("enter opertor symbol :")

if o=='+':
 print("addition the number is :",a+b)
elif o=='-':
 print(" subtration the number is :",a-b)
elif o=='*':
 print("multiplication the number is :",a*b)
elif o=='/':
 print(" divison the number is :",a/b)
elif o=='%':
 if a%b==0: 
  print(" modulus the number is :",a%b) 
 else:
  print(" notmodulus the number is :",a%b)  
else:
 print("invalid opertor")  
"""



"""Task 17: Income Tax Calculator
Write a Python program that accepts annual income and calculates tax using the following 
simplified tax slabs:Annual Income	Tax Rate
Up to ₹2,50,000	0%
₹2,50,001–₹5,00,000	5%
₹5,00,001–₹10,00,000	20%
Above ₹10,00,000	30%

Note: For this exercise, apply the selected slab's rate to the entire income. This is a simplified
 exercise, not an actual tax calculation.

# Accept annual income from the user
income = float(input("Enter your annual income (in ₹): "))

# Determine the applicable tax rate based on the income slab
if income < 0:
    print("Invalid input. Income cannot be negative.")
else:
    if income <= 250000:
        tax_rate = 0.0
    elif income <= 500000:
        tax_rate = 0.05
    elif income <= 1000000:
        tax_rate = 0.20
    else:
        tax_rate = 0.30

    # Calculate total tax by applying the slab rate to the entire income
    tax = income * tax_rate
    net_income = income - tax

    # Display the results
    print(f"\nAnnual Income: ₹{income:,.2f}")
    print(f"Applicable Tax Rate: {tax_rate * 100:.0f}%")
    print(f"Total Tax Payable: ₹{tax:,.2f}")
    print(f"Net Income After Tax: ₹{net_income:,.2f}")

"""


"""Task 18: Movie Ticket Pricing

Write a Python program that accepts a person's age and calculates the movie ticket price.

Conditions:

Age	Ticket Price
Below 5 years	Free
5–12 years	₹100
13–18 years	₹150
19–59 years	₹200
60 years and above	₹120

Display an invalid age message for negative ages.
"""
age=int(input("enter age:"))

if age<=5:
  t="free"
elif 5<=age<=12:
  t="100"
elif 13<=age<=18:
  t="150"
elif 19<=age<=59:
  t="200"
elif age>=60:
  t="120"
else:
  t="invalibd"
print("your tiket price is :",t)
  
"""Task 19: Online Shopping Discount

Write a Python program that accepts the total shopping amount and calculates the discount.

Shopping Amount	Discount
Below ₹1,000	0%
₹1,000–₹4,999	5%
₹5,000–₹9,999	10%
₹10,000 and above	20%

Display the following details:

Original amount.
Discount percentage.
Discount amount.
Final payable amount.
a=5000

if a<1000:
  discount=0 
elif 1000<=a<5000:
  discount=5 
elif 5000<=a<10000:
  discount=10 
elif a>=10000:
  discount=20 

c=a*discount/100
print(f"orignal amount:{a}rs")
print(f"orignal discount in :{discount}%")
print(f"discounted amount:{c}rs")
print(f"final payble amount:{a-c}rs")
"""


"""Task 20: Employee Bonus Calculator

Write a Python program that accepts an employee's salary and years of experience.

Apply the following conditions:

Experience	Bonus
Below 1 year	No bonus
1–3 years	5% bonus
4–6 years	10% bonus
Above 6 years	15% bonus
"""
s=float(input("enter your salary:"))
y=float(input("enter year of expirence:"))

if y<1:
  b="no bonus"
elif 1<=y<=3:
  b=s*0.05
elif 4<=y<=6:
  b=s*0.10
elif y<6:
  b=s*0.15
  
print("your bounus:",b)