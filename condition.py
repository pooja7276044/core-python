#example
#ladder staement means (if,elif,else)
'''maeks=95   -a grade
marks=83   -b grade
marks=65-80 -c grade
marks=35-65  - d grade 
failed '''


'''marks = int(input("enter marks"))

if marks >= 90:
    print("A Grade")
elif marks >= 80:
    print("B Grade")
elif marks >= 65:
    print("C Grade")
elif marks >= 35:
    print("D Grade")
else:
    print("Failed")'''




'''a = 10
b = 25
c = 15
number=int(input("enter number"))

if a > b and a > c:
    print("Greatest number is", a)
elif b > a and b > c:
    print("Greatest number is", b)
else:
    print("Greatest number is", c)
'''

#nested if

'''num=int(input("enter no:"))
if(num>0):
   print("positive no")
   if(num%2==0):
      print("even no")
'''


'''username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "1234":
        print("Login Successful")
    else:
        print("Wrong Password")
else:
    print("Wrong Username")'''




#if Statement 
    
#Example 1: Age check

'''age = 20

if age >= 18:
    print("You are eligible to vote")

#Example 2: Number positive hai
num = 10

if num > 0:
    print("Number is positive")

 #Example 3: Number 10 se greater
num = 15

if num > 10:
    print("Number is greater than 10")

 #Example 4: Student pass hai
marks = 75

if marks >= 35:
    print("Student is passed")


#Example 5: Password check
password = "1234"

if password == "1234":
    print("Correct password")      


#if-else 


#Example 1: Even or Odd
num = 8

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


#Example 2: Adult or Minor
age = 16

if age >= 18:
    print("Adult")
else:
    print("Minor")


#Example 3: Pass or Fail
marks = 30

if marks >= 35:
    print("Pass")
else:
    print("Fail")


#Example 4: Positive or Negative
num = -5

if num >= 0:
    print("Positive number")
else:
    print("Negative number")


#Example 5: Login
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Invalid username or password")


 #if-elif-else — 


#Example 1: Grade
marks = 83

if marks >= 90:
    print("A Grade")
elif marks >= 80:
    print("B Grade")
elif marks >= 60:
    print("C Grade")
elif marks >= 35:
    print("D Grade")
else:
    print("Fail")


#Example 2: Positive, Negative or Zero
num = 0

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


#Example 3: Greatest number
a = 20
b = 35
c = 15

if a > b and a > c:
    print("A is greatest")
elif b > a and b > c:
    print("B is greatest")
else:
    print("C is greatest")



#Example 4: Day number
day = 3

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
else:
    print("Invalid day")


#Example 5: Temperature
temp = 35

if temp >= 40:
    print("Very Hot")
elif temp >= 30:
    print("Hot")
elif temp >= 20:
    print("Normal")
else:
    print("Cold")   




 #nested-if


 # 1. Age + ID Check
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")

 #Username + Password Login

username = "admin"
password = "1234"

if username == "admin":
    if password == "1234":
        print("Login successful")  

#3. Pass + Grade A
marks = 95

if marks >= 35:
    if marks >= 90:
        print("Pass - A Grade")

 #Driving Eligibility
age = 22
license = True

if age >= 18:
    if license:
        print("You can drive")


#. ATM Withdrawal
balance = 5000
amount = 2000

if amount > 0:
    if amount <= balance:
        print("Withdrawal successful")


#Exam Eligibility
attendance = 80
fees_paid = True

if attendance >= 75:
    if fees_paid:
        print("Student can appear for exam")


 #Shopping Discount
amount = 1500
member = True

if amount >= 1000:
    if member:
        print("You get a discount")'''


#Job Eligibility
age = 24
qualification = "MSc"

if age >= 21:
    if qualification == "MSc":
        print("You are eligible for the job")       

    
    

