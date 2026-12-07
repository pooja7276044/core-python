
'''for i in range(1,11,1):
  print(i)

for i in range(1,11):
  print("pooja")


  #1 to 10 no suare
  #1 to 10 no cube
  #even no1 to 10
  #odd no 1 to 10
  #some of n natural no(1to10)
  #even & their sum
  #odd no & their sum


  # while loops
  1. 1 to 10 numbers ke Square
  i = 1

while i <= 10:
    print(i, "square =", i * i)
    i = i + 1


2. 1 to 10 numbers ke Cube
i = 1

while i <= 10:
    print(i, "cube =", i * i * i)
    i = i + 1

3. Even numbers 1 to 10
i = 1

while i <= 10:
    if i % 2 == 0:
        print(i)
    i = i + 1

    4. Odd numbers 1 to 10
i = 1

while i <= 10:
    if i % 2 != 0:
        print(i)
    i = i + 1

5. Sum of natural numbers 1 to 10
i = 1
sum = 0

while i <= 10:
    sum = sum + i
    i = i + 1

print("Sum =", sum)

6. Even numbers and their sum
i = 1
sum = 0

while i <= 10:
    if i % 2 == 0:
        print(i)
        sum = sum + i
    i = i + 1

print("Even sum =", sum)

7. Odd numbers and their sum
i = 1
sum = 0

while i <= 10:
    if i % 2 != 0:
        print(i)
        sum = sum + i
    i = i + 1

print("Odd sum =", sum)




#recerse prg 
num = 234

rev=123
#num = int(input("enter no:"))

while(num > 0):
 rem = num % 10
 rev=rev*10+rem
 num = num // 10
 print(rev)




'''
'''i = 1

while i <= 10:
    print(i)
    i = i + 1


    i = 1

while i <= 10:
    print("pooja")
    i = i + 1

 
# 1 to 10 no cube
    i = 1

while i <= 10:
    print(i, "cube =", i * i * i)
    i = i + 1


    i = 1

while i <= 10:
    if i % 2 == 0:
        print(i)
    i = i + 1


    i = 1

while i <= 10:
    if i % 2 != 0:
        print(i)
    i = i + 1

#some of n natural no(1to10)
i = 1
sum = 0

while i <= 10:
    sum = sum + i
    i = i + 1

print("Sum of natural numbers =", sum)'''


# pallindrom number


'''num=int(input("enter no"))
rev=0
temp=num
while(num>0):
 rem=num%10
 rev=rev*10+rem
 num=num//10
print("rev no is:",rev)
if(temp==rev):
    print("given no is pallindrom no")
else:
    print("given no is pallindrom no")
'''

#armstrong no


'''num = int(input("enter no"))
sum = 0
temp = num
while(num>0):
 rem = num%10
 sum = sum+rem**3
 num = num//10
print("rev no is:",sum)
if(temp==sum):
    print("given no is armstrong  no")
else:
    print("given no is armstrong  no")'''


#1.input -123
# output-6

#2. input - 243
# output - 12 

#1.input -123
# output-6
'''num = 123
sum = 0
temp = num
while(num>0):
 rem = num%10
 sum = sum+rem**3
 num = num//10
print("rev no is:",sum)
if(temp==sum):
    print("given no is armstrong  no")
else:
    print("given no is armstrong  no")

    #2.#2. input - 243
    # output - 24

num = int(input("enter no"))
sum = 0
temp = num
while(num>0):
 rem = num%10
 sum = sum*rem
 num = num//10
print("rev no is:",sum)
if(temp==sum):
    print("given no is armstrong  no")
else:
    print("given no is armstrong  no")'''












