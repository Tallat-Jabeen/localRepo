#print("Hello World")
#print("My Name is Tallat Jabeen.","I'm 25 years old")
#print(5-4)
#print(25/5)
#print(2*3)
#name= "Tallat Jabeen"
#age= 25
#price= 24.5
#print (name)
#print("My Name is: ", name)
#print ("My age is: ", age)
#print("the price of my bag is: ", price) 

#age1= False
#name1= None
#print(age1)
#print(name1)
#val = int(input("entre your name: "))
#name = input("Entre your name:")
#age=input("Entre your age:")


#str1 = "this is string"
#str2 = "2nd type of string. \n3rd type of string."
#print (str2)
#print(str1+str2)
#len1= len(str1)
#print (len1)
#ch= str1[2]
#print(ch)

"""food = "Pizza"
my_gmail = "talatjabeennas@gmail.com"
print(f"this is my gmail which is:{my_gmail}")
print("the {food} is my delisious")
print(f"I like: {food}")
print(type(food))"""

"""name = input ("What is your name:")
print(f"my name is:{name}")
length= float(input("enter your length:"))
width= float(input("enter your width:"))
area= length * width
print (f"this is the total area: {area}")"""

#Shoping cart Program
"""item= input("what item would you like to buy:")
price= float(input("What is the price of the item:"))
quantity=int(input("How many would you like:"))
total= price* quantity
print(f"you have bought {quantity} {item}")
print(f"the total is: {total}")"""

#import math

"""print(math.pi)
print(math.e)
print (math.sqrt(25))
x=64
result = math.sqrt(x)
print(result)"""

"""radius = float(input("Enter the value of the radius: "))
circumference = 2 * math.pi * radius
print (f"the circumference is: {round(circumference)}")"""

"""import math"""
"""radius= float(input("Entre the value of radius: "))
radius **= 2
area = math.pi * radius
radius = pow(radius, 2)
area = math.pi * radius
print(f"the area is:{round(area)}")"""

"""a= int(input("Enter the value of a:"))
b= int(input("Enter the value of b:"))
c = math.sqrt(pow(a, 2) + pow(b, 2))
print(f"the value of c is: {(c)}")"""

#Python calculator
"""num1= float(input("Enter 1st number:"))
num2= float(input("Enter 2nd number:"))
operater = input("Enter an operater (+, -, *, /):")
if operater== "+":
    Result = num1 + num2
elif operater=="-":   
    Result = num1 - num2
elif operater=="*":    
    Result = num1 * num2
elif operater=="/":  
    Result = num1 / num2
else: 
    print("Invalid operator")
print(round(Result)) """

#ternary operator
"""num= int(input("enter a number:"))
result= "Even" if num % 2 == 0 else "Odd"
print (f"Result: {result}")"""

#While loop
#name = input("Enter your name")

"""while name=="":
    print("You didn't enter your name")
    name = input("Enter your name:")
print(f"Hello {name}")"""

#for loop

#for x in reversed(range(1,11)):
    #print (x)
#print("happy new year!")
"""import datetime

x = datetime.datetime.now()
print(x)"""
"""import datetime

x = datetime.datetime.now()

print(x.year)
print(x.strftime("%A"))"""

# nested loop
# for x in range (3):
#     for y in range(1, 10):
#         print(y, end=" ")
       

#Lists
# list = ["a", "b", "c", "d"]
# print(list)
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# thislist [0:1]= ["blue", "red"]
# print (thislist)

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[3])
# print(thislist[::-1])

for x in thislist:
    print(thislist)
# thislist.remove("banana")
# thislist.sort()
# print(thislist)

# thislist.appear(orange)