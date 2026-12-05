#atm
balance=5000
pin=1234

def withdraw():
 global balance
 balance-=i

def deposite():
 global balance
 balance+=i

def bal():
 global balance
 print("my bank balance is :",balance)
 
a=int(input("enter pin:"))

if a==pin:
 i=int(input("enter amount:"))
 choice=int(input("enter choice"))
 print("withdraw money:",withdraw())
 print("withdraw money:",())

else:
 print("enter correct pin")   
