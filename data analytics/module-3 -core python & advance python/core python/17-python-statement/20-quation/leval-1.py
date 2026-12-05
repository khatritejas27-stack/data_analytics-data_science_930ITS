#Level 1: Basic Conditional Statements
"""Task 1: Positive, Negative, or Zero
Write a Python program that accepts a number from the user and checks whether it is positive, negative, or zero.
"""
num=-50
if num>0:
 print("positive number")
elif num<0:
 print("negative number")
else:
 print("number is zero")

"""Task 2: Even or Odd
Write a Python program that accepts an integer and checks whether it is even or odd."""
a=5
if a%2==0:
 print("its even number:",a)
else:
 print("its odd number:",a)

"""Task 3: Voting Eligibility
Write a Python program that accepts a person's age and checks whether the person is eligible to vote (18 years or above).

age=int(input("enter your age :"))
if age>=18:
 print("you are eligible to vote")
else:
 print("you are not eligible to vote for under age")
"""
"""Task 4: Greatest of Two Numbers
Write a Python program that accepts two numbers and displays the greatest number.
If both numbers are equal, display an appropriate message."""

first_num=10
second_num=5
if first_num<second_num:
  print("grater number is second number:",second_num)
elif first_num==second_num:
  print("both are same number is:",second_num,first_num)
else:
  print("grater number is first number:",first_num)


"""Task 5: Divisibility Check
Write a Python program that accepts an integer and checks whether it is divisible by both 5 and 11.
"""
i=int(input("enter a integer number :"))

if i%5==0 and i%11==0:
 print("these number divisable by both 5 and 11 :",i)
else:
 print("these number not divisable by both 5 and 11:",i)
 