# examples 
emp=["rajesh","brijesh","umesh"]
print(emp)
print(type(emp))
print(emp[0])
print(emp[1])
print(emp[2])

# iterate list applied loop 
print("===============iterate list====================")
for e in emp:
    print(e)
    print(type(e))
    
# slicing in list
print("===============slicing in list======================")
print(emp[1:0])
print(emp[0:-1])
print(emp[0::-1])
print(emp[::-1])
print(emp[0:-1])
print(emp[0:-2])

# list defined as constructor 
print("==================defined as constructor=====================")
employee=list(["brijesh",35,"IT","150 feet ring road rajkot","BBD"])
print(employee)
print(type(employee))
print(employee[0])
print(employee[0:-2])
print(employee[::-1]) 

# iterate
for em in employee:
    print(em) 
    print(type(em))
    

#list will store multiple data key with value inside of dictory
import pandas as pd
import numpy as np
data={

    "id":[1001,1002,1003,1004],
    "name":["brijash","rajesh","deep","tej"],
    "age":[35,20,35,25],
    "salary":[200000,20000,60000,50000]
}

print(data)
print(data["id"])
print(data["name"])
print(data["age"])
print(data["salary"])

print("===========================")
#convert it in tabulare formate
df=pd.DataFrame(data)
print(df)
print("===========================")
print("max value:",df["salary"].max())
print("min value:",df["salary"].min())
print("sum of salary :",df["salary"].sum())
print("averagee :",df["salary"].mean())

