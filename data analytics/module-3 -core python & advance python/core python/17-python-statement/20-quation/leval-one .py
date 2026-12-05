#Q1. Even or Odd Counter
#- Take 10 numbers from the user.
#- Check whether each number is even or odd.
#- Count total even and odd numbers.
#- Display both counts.
#even_count=0
#odd_count=0
#
#for i in range(0,10):
# i= int(input("enter a number :"))
# if i%2==0:
#  even_count+=1  # even_count = even_count+1
# else:
#  odd_count+=1  # odd_count = odd_count+1
# 
#print("even number",even_count)   
#print("odd number",odd_count)  

#Q2. Positive, Negative and Zero Counter
#- Take 15 numbers from the user.
#- Count positive numbers, negative numbers, and zeros.
#- Display the count of each category.

#positive_count = 0
#negtive_count = 0
#zero_count = 0

#for j in range(0,15):
# j= int(input("enter a number:"))
# if 0<j:
#  positive_count+=1
# elif 0>j:
#  negtive_count+=1
# else:
#  zero_count+=1
#print("positive count:",positive_count) 
#print("negtive count:",negtive_count) 
#print("zero count:",zero_count) 

#Q3. Multiplication Table
#- Take a number from the user.
#- Print its multiplication table from 1 to 10.
#- Calculate the sum of all 10 multiplication results.
#sum=0
#m=int(input("enter multpliction number"))
#for j in range(1,11):
# e=m*j 
# print(f"{e}={m}X{j}")
# sum+=e # sum=e+e
#print(sum) 

#Q4. Sum of Digits
#- Take an integer from the user.
#- Calculate the sum of its digits using a while loop.
#- Display the final sum.

#Example:
#Input: 4567
#Output: 22

# Take an integer from the user
#num = int(input("Enter an integer: "))

# Use abs() so the program also works cleanly if a negative number is entered
#temp = abs(num)
#digit_sum = 0

# Calculate the sum of digits using a while loop
#while temp > 0:
#    digit = temp % 10      # Extract the last digit
#    digit_sum += digit     # Add the digit to the total sum
#    temp //= 10            # Remove the last digit
#
## Display the final sum
#print(f"Sum of digits: {digit_sum}")

#Q5. Number Guessing Game
#- Store a secret number.
#- Allow the user to guess the number.
#- Display "Too High" if the guess is greater.
#- Display "Too Low" if the guess is smaller.
#- Stop when the correct number is guessed.


secrate_number=50
 
while True:
  g=int(input("guess number"))
  if g>secrate_number:
    print("Too high")  
  elif g<secrate_number:
    print("Too low")  
  else:
    print("your guess is right") 
  break

        