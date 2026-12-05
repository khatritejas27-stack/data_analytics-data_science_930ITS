#Level 2: If-Elif-Else Statements
"""Task 6: Greatest of Three Numbers
Write a Python program that accepts three numbers and finds the greatest among them.
Also handle the case where all three numbers are equal.

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

# Check if all three numbers are equal
if num1 == num2 == num3:
    print("All three numbers are equal.")

# Compare numbers using conditional statements
elif num1 >= num2 and num1 >= num3:
    print(f"The greatest number is: {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"The greatest number is: {num2}")
else:
    print(f"The greatest number is: {num3}")"""

"""Task 7: Student Grade Calculator

Write a Python program that accepts marks from 0 to 100 and displays the grade according to the following criteria:

Marks	Grade
90–100	A+
80–89	A
70–79	B
60–69	C
50–59	D
Below 50	Fail

Display an invalid marks message if the entered marks are outside the range.
mark=float(input("enter a mark:"))
if 100>mark>=90:
  print("A+")
elif 80>=mark>=89:
  print("A")
elif 70>=mark>=79:
  print("B")  
elif 60>=mark>=69:
  print("C")  
elif 50>=mark>=59:
  print("D")
elif mark<50:
  print("fail")
else:
  print("invalid mark")
"""
     
"""Task 8: Weekday Checker

Write a Python program that accepts a number from 1 to 7 and displays the corresponding weekday.

Number	Weekday
1	Monday
2	Tuesday
3	Wednesday
4	Thursday
5	Friday
6	Saturday
7	Sunday

Display an invalid input message for any other number.
a=int(input("enter a number:"))
if a>7:
 print("invalid number")
elif a==1:
  print("Monday")
elif a==2:
  print("Tuesday")
elif a==3:
  print("Wednesday")
elif a==4:
  print("Thursday")
elif a==5:
  print("Friday")
elif a==6:
  print("Saturday")
elif a==7:
  print("Sunday")
else:
  print("you enter wrong number")
"""


"""Task 9: Month Checker

Write a Python program that accepts a month number (1–12) and displays the corresponding month name and number of days.
month=int(input("Enter a month number (1-12):"))
if month == 1:
    print("January - 31 days")
elif month == 2:
    print("February - 28 or 29 days (29 in a leap year)")
elif month == 3:
    print("March - 31 days")
elif month == 4:
    print("April - 30 days")
elif month == 5:
    print("May - 31 days")
elif month == 6:
    print("June - 30 days")
elif month == 7:
    print("July - 31 days")
elif month == 8:
    print("August - 31 days")
elif month == 9:
    print("September - 30 days")
elif month == 10:
    print("October - 31 days")
elif month == 11:
    print("November - 30 days")
elif month == 12:
    print("December - 31 days")
else:
    print("Invalid input! Please enter a number between 1 and 12.")
"""


"""Task 10: Electricity Bill Calculator

Write a Python program that accepts the number of electricity units consumed and calculates the bill using the following rates:

Units	Rate
0–100	₹2 per unit
101–200	₹3 per unit
201–300	₹5 per unit
Above 300	₹7 per unit

Note: Apply the selected rate to all units consumed in the selected slab. Display the total bill.
"""
unit=int(input("enter unit:"))
if unit<=100:
  bill=unit*2
elif 101<=unit<=200:
   bill = (100 * 2) + ((unit - 100)* 3)  
elif 201<=unit<=300:
   bill = (100 * 2) +(100 * 3)+ ((unit -200)* 5) 
else:
   bill = (100 * 2) +(100 * 3) + (100 * 5) +((unit -300)* 7) 
print("total bill:",bill)    
