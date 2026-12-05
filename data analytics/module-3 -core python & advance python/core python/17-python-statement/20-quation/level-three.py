## Level 3: Advanced (11–15)

### Q11. Palindrome Number
"""- Take an integer from the user.
- Reverse the number using a while loop.
- Check whether the original and reversed numbers are equal.

Example:
Input: 121
Output: Palindrome

p=int(input("enter a number:"))
reversed_number=0
original_number=p
while p>0:
 digit=p % 10
 reversed_number=(reversed_number*10)+digit
 p=p//10

print(digit)
print(reversed_number)
print(p)

if original_number==reversed_number:
 print("Palindrome")
else:
 print("not a 1Palindrome")
   
"""


### Q12. Armstrong Number Checker
"""- Take a number from the user.
- Calculate the sum of each digit raised to the power of the number of digits.
- Check whether the result equals the original number.

Example:
Input: 153
Output: Armstrong Number
num = int(input("Enter a number: "))

# Negative numbers are not Armstrong numbers
if num < 0:
    print(f"{num} is not an Armstrong number.")
else:
    original_num = num
    sum_of_powers = 0

    # Count the number of digits using a loop
    temp = num
    digits = 0
    if temp == 0:
        digits = 1
    else:
        while temp > 0:
            digits += 1
            temp = temp // 10

    # Calculate the sum of each digit raised to the power of total digits
    temp = num
    while temp > 0:
        digit = temp % 10
        sum_of_powers += digit ** digits
        temp = temp // 10

    # Check if the result matches the original number
    if original_num == sum_of_powers:
        print(" Armstrong number.")
    else:
        print(" not Armstrong number.")
"""

### Q13. Fibonacci Series
"""- Take the number of terms from the user.
- Generate the Fibonacci series using a loop.
- Display the series.

Example:
Input: 7
Output: 0 1 1 2 3 5 8
num = int(input("Enter a number: "))
a=0
b=1
if num<0:
 print("please enter posative number")
elif num==1:
 print("fibbonachi secuance")
 print(a)
else:
 print("fibbonachi secuance")
 count=0
while count < num :
 print(a,end="")
 next_num=a+b
 a=b
 b=next_num
 count+=1  
"""

### Q14. Login Authentication System
"""- Store a predefined username and password.
- Ask the user to enter login credentials.
- Allow a maximum of 3 attempts.
- Display "Login Successful" if credentials are correct.
- Display "Account Locked" after 3 incorrect attempts.
username=50
password=8520

for i in range(1,4):
 user=int(input("enter your username: "))
 pin=int(input("enter your password: "))
 if user==username and pin==password:
  print("login succesful")
  break
 elif i<3:
  print("try again") 
  
 else :
  print("account locked")   
  break
"""
 

# Q15. Find All Prime Numbers in a Range
"""- Take a starting number and ending number.
- Find all prime numbers within that range.
- Count the total prime numbers.
- Display all prime numbers and their count.
"""

st_num=int(input("enter a starting number: "))
ed_num=int(input("enter a ending number: "))


for i in range(st_num,ed_num):
 for j in range(1,4):
   if i % j != 0:
    is_prime=False
    print(i)
   else:
    is_prime=True
    break

  
   

"""# Prime numbers must be greater than 1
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