"""Level 3: Nested Conditional Statements
Task 11: Login Authentication
Write a Python program that asks the user to enter a username and password.

Conditions:

If the username is correct, check the password.
If both are correct, display "Login Successful".
If the username is incorrect, display "Invalid Username".
If the password is incorrect, display "Invalid Password".

Use the following credentials:

Username: admin
Password: python123
user=input("enter your user name:")
pasd=input("enter your password:")
Username="admin"
Password="python123"

#if user==Username:
 #print("check the password")
if user==Username and pasd==Password:
 print("Login Successful")
elif user!=Username:
 print("Invalid Username")
elif pasd!=Password:
 print("Invalid Password")
"""


"""
Task 12: ATM Withdrawal

Write a Python program that accepts the account balance and withdrawal amount.
Conditions:

Check whether the withdrawal amount is positive.
Check whether the withdrawal amount is a multiple of 100.
Check whether sufficient balance is available.
If all conditions are satisfied, display the remaining balance.
b=int(input("enter balance amount:"))
w=int(input("enter withdraw amount:"))
if w<=0:
 print("enter positive amount")
elif w%100!=0:
 print("enter amount is a multiple of 100.")
elif w>b:
 print("insufficient balance is available")
else:
 b-=w
 print("withdraw succesful")
 print("remaning balance is :",b)
"""


"""Task 13: Triangle Validity Checker

Write a Python program that accepts three angles of a triangle.

Conditions:

Check whether all angles are positive.
Check whether the sum of all three angles is 180 degrees.
If valid, display "Valid Triangle".
Otherwise, display "Invalid Triangle".
a=int(input("enter a first angle:"))
b=int(input("enter a second angle:"))
c=int(input("enter a third angle:"))
d=a+b+c
if a<0 and b<0 and c<0:
 print("enter postive number")
elif d==180:
 print("Valid triangle")
else:
 print("Invalid triangle")
"""

 
"""
Task 14: Leap Year Checker

Write a Python program that accepts a year and checks whether it is a leap year.

Rules:

A year divisible by 400 is a leap year.
A year divisible by 100 but not 400 is not a leap year.
A year divisible by 4 but not 100 is a leap year.
All other years are not leap years.

y=int(input("enter a year: "))
if y%400==0:
 print("It is leap year",y)
elif y%100==0 and y%400!=0:
 print("It is not leap year",y)
elif y%4==0 and y%100!=0:
 print("It is leap year",y)
else:
 print("It is not leap year")
"""


"""Task 15: Character Type Checker

Write a Python program that accepts a single character and checks whether it is:

An uppercase alphabet.
A lowercase alphabet.
A digit.
A special character.
"""
a=input("enter a single charater:")
if len(a)!=1:
 print("invalid input")
elif 'A'<=a<='Z':
 print(f"{a} is a Uppercase alphabet")
elif 'a'<=a<='z':
 print(f"{a} is a Lowercase alphabet")
elif 0<=a<=9:
 print(f"{a} is a digit")
else:
 print(f"{a} is a special character")
    