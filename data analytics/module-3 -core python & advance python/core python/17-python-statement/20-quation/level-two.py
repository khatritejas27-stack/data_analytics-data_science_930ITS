## Level 2: Intermediate (6–10)
#### Q6. Electricity Bill Calculator
#Calculate the electricity bill based on units consumed:
#- First 100 units: ₹5 per unit.
#- Next 100 units: ₹7 per unit.
#- Above 200 units: ₹10 per unit.

#Use conditional statements to calculate the total bill.

#unit=int(input("enter unit:"))
#if unit<100:
#  bill=unit*5
#elif unit<=200:
#   bill = (100 * 5) + ((unit - 100)* 7)  #100*5 + (105-5)*7 
#else:
#   bill = (100 * 5) +(100 * 7)+ ((unit -200)* 10) # 100*5 + 100*7+ (205-200)*10

#print("total bill",bill)    

#### Q7. Prime Number Checker
#- Take a number from the user.
#- Check whether it is prime or not.
#- Use a loop to check divisibility.
#- Display the result.
""""
num=int(input("enter a number: "))
# Prime numbers must be greater than 1
if num <= 1:
    print(f"{num} is not a prime number.")
else:
    is_prime = True

for i in range(2, int(num ** 0.5) + 1):
   if num % i == 0:
    is_prime = False
    break


if is_prime:
  print(f"{num} its a prime number")
else:
  print(f"{num} its not a prime number")
"""  

# Q8. Factorial Calculator
#- Take a number from the user.
#- Calculate its factorial using a loop.
#- Display the result.

#Example:
#Input: 5
#Output: 120
"""
num = int(input("enter number:"))
factorial=1
for i in range(1, num + 1):
 factorial *= i # fact=fact*i
# Display the result
print(f"The factorial of {num} is {factorial}.")
"""
#### Q9. ATM Simulation

#Create a simple ATM program with the following options

#1. Check Balance
#2. Deposit Money
#3. Withdraw Money
#4. Exit

#Requirements:
#- Use a while loop to display the menu repeatedly.
#- Use conditional statements for each option.
#- Do not allow withdrawals greater than the available balance.
#- Exit when the user selects option 4.

## Q10. Student Grade Calculator
#- Take marks of 5 subjects.
#- Calculate total marks and percentage.
#- Assign grades using the following conditions:

#| Percentage | Grade |
#|---|---|
#| 90–100 | A+ |
#| 80–89 | A |
#| 70–79 | B |
#| 60–69 | C |
#| 40–59 | D |
#| Below 40 | Fail |
#
#Also check whether any subject has marks below 35.
#
#---
total_mark=0
for i in range(1,6):
 mark=int(input(f"enter a subject {i} mark: ")) 
 total_mark+=mark
print("total mark",total_mark)
total_score=total_mark/500*100
if mark<35:
  grade="fail in subject"
elif 100>=total_score>=90 :
 grade="A+" 
elif 89>=total_score>=80:
   grade="A" 
elif 79>=total_score>=70:
   grade="B" 
elif 69>=total_score>=60:
   grade="C" 
elif 59>=total_score>=40:
  grade="D" 
elif total_score<40:
  grade="fail"
else:
  grade="wrong number enter"

print("total score in percentage",total_score)
print("your grade is :",grade)