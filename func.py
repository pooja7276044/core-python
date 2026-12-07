

'''def display():
    print("hello world")

display()
display()
display()

#positive or negative no

def check_number(n):
    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")

check_number(-5)



# check even or odd no usinf function

def check_number(n):
    if n % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

check_number(8)




#palindrome

def palindrome(num):
    original = num
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    if original == reverse:
        print("Palindrome Number")

        if original % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")
    else:
        print("Not a Palindrome Number")


palindrome(121)



#armstrong

def armstrong(n):
    temp = n
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit ** 3
        n = n // 10

    if total == temp:
        print(temp, "is an Armstrong number")

        if temp % 2 == 0:
            print("Armstrong number is Even")
        else:
            print("Armstrong number is Odd")
    else:
        print(temp, "is not an Armstrong number")


num = int(input("Enter a number: "))
armstrong(num)


# 
# 
# 
# factorial no 

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact

num = int(input("Enter a number: "))

result = factorial(num)

print("Factorial =", result)



#arguments
# required arguments
def add (a,b):
    print(a-b)
add(10,55)
add(55,45)

#default argument


def show(name,city="pune"):
    print("hello my name is",name,"and i am from ",city)
show("aryan")
show("ajinkya","mumbai")

#keyword arguments

def show(name,age,city):
    print(name,age,city)
show(age="23",name="pooja",city="pune")

# variable leng-argu

def show(name,*value):
    print(name,value)
show("aryan",10,20,30,40,50,60)
show("pari",55,22,33)


show(10,20,30,40)#100
show(10,20)#30
show(10,20,30)#60



def show(*value):
    sum=0
    for i in value:
        sum=sum+i
    print("sum",sum)
show(10,20,30,40)#100
show(10,20)#30
show(10,20,30)#60

#  return statement 
#  print and return difference

def add(a,b):
    return a+b
print(add(10,20))



def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

num = int(input("Enter a number: "))
result = factorial(num)
print("Factorial =", result)



#palindrome using return keyword

def palindrome(n):
    rev = 0
    temp = n

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if temp == rev:
        return "Palindrome"
    else:
        return "Not Palindrome"

result = palindrome(121)
print(result)



#armstrong using return keyword

def armstrong(n):
    temp = n
    digits = len(str(n))
    total = 0

    while n > 0:


        digit = n % 10
        total = total + digit ** digits
        n = n // 10

    if temp == total:
        return "Armstrong"
    else:
        return "Not Armstrong"

result = armstrong(153)
print(result)



#palindrome using return keyword

def palindrome(n):
    rev = 0
    temp = n

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if temp == rev:
        return "Palindrome Number"
    else:
        return "Not a Palindrome Number"


num = int(input("Enter a number: "))
result = palindrome(num)
print(result)






# factorial using return statement
def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact

num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    result = factorial(num)
    print("Factorial =", result)
    


#gratest of two no
#no posi or neg
#no cube

# gratest of two no

maximum = lambda a, b: a if a > b else b
print(maximum(15, 25))

# cube

cube = lambda x: x ** 3
print(cube(3))


# suare 

square = lambda n:n*n
print(square(5))

# posi or neg



check = lambda x: "positive no" if x>0 else "negative"
print(check(12))


# recursion

def fact(n):
    if n==1:
       return 1
    else :
         return n*fact(n-1)
print(fact(6))

'''

# even or odd

'''num = 8

check = lambda num: "Even number" if num % 2 == 0 else "Odd number"

print(check(num))


# check no is 0 or not 

result = lambda n: "Zero" if n == 0 else "Not Zero"

print(result(0))




# adult or minor
age = 16

check = lambda age: "Adult" if age >= 18 else "Minor"

print(check(age))

# pass or fail


check = lambda marks: "Pass" if marks >= 35 else "Fail"

print(check(30))



# voting eligibility

age = lambda a: "Eligible" if a >= 18 else "Not Eligible"

print(age(18))


# find max two no


maximum = lambda x, y: x if x > y else y

print(maximum(15,30))


# check pass or distinction



marks = lambda m: "Distinction" if m >= 75 else "Pass"

print(marks(85))



# adult or minor


check = lambda age: "Adult" if age >= 18 else "Minor"

print(check(16))


# check tempreture

temp = 35

check = lambda t: "Hot" if t > 30 else "Normal"

print(check(temp))


# Check Divisibility by 5

num = 25

check = lambda n: "Divisible by 5" if n % 5 == 0 else "Not Divisible by 5"

print(check(num))
'''
'''
# nested if

#1. Age + ID Check

#age = 20
#has_id = True

check = lambda age, has_id: "Entry allowed" if age >= 18 and has_id else "Entry denied"

print(check(20, 'true'))


# username and password login

username = "admin"
password = "1234"

login = lambda username, password: "Login successful" if username == "admin" and password == "1234" else "Login failed"

print(login(username, password))


# pass + grade A


marks = 95

grade = lambda marks: "Pass - A Grade" if marks >= 35 and marks >= 90 else "Pass" if marks >= 35 else "Fail"

print(grade(marks))


# driving eligibility


driving = lambda age, license: "You can drive" if age >= 18 and license else "You cannot drive"

print(driving(22, 'true'))


# atm withdrawal


withdraw = lambda balance, amount: "Withdrawal successful" if amount > 0 and amount <= balance else "Insufficient balance or invalid amount"

print(withdraw(5000, 2000))

# voting eligibility

'''


# map method

def squ(x):
    return x*x

t=(1,2,3,4,5,6,7)
ut=map(squ,t)
print(list(ut))



# pass statement

def demo():
    pass
demo()






