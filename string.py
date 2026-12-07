# string

# single quates

'''str1='hello'

print(str)

# double quates

str2="hello"

print(str)

# triple  quates



str3=hello 

 i am learning python

print(str)


str="hello world"
print(str[1])
print(str[4])
print(str[4])
print(str[10])
print(str[2])

str="hello world"
print(str[-3])
print(str[-4])
print(str[-10])
print(str[-5])
print(str[-11])



str="hello world"

print(str[1:4])
print(str[4:8])
print(str[7:11])
print(str[3:7])


print(str[0:7:3])


# methods
#capitalize string

str1="welcome"
str2=str1.capitalize()
print(str2)
print(id(str1))
print(id(str2))

# isupper and lower string
str="welcome"
str2=str.isupper()
str3=str.lower()
print(str2)
print(str3) 

# length

str="welcome"
print(len(str))


str="python"
str2=str.isupper()
print(str2)


str="welcome"
str2=str.islower()
print(str2)


#replace


str="java is a prg lang"
str2=str.replace("java","python")
print(str2)


# join

str=""
list=['h','e','l','l','o']
str2=str.join(list)
print(str2)

#index

str="welcome"
str2=str.index("c")
print(str2)

# rfind
str="welcome"
str2=str.rfind("e")
print(str2)


#str="welcome to python"
#str2=str.index("p",15,21)
#print(str2)

#partition

str="python is programming lang"
str2=str.partition("is")
print(str2)

 #split

str="python is programming lang"
str2=str.split()
print(str2)


# count

str="hello welcome"
str2=str.count("e")
print("accurance",str2)


# count the no of vowels in given string

s="programming"
count=0
for ch in s:
    if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u':
        count+=1
        print(count)


# 1.count spaces 
s="python is a prg lsanguage"
count=0
for ch in s:
    if ch==" ":
       count+=1
print("total space ",count)

#2. count a 
s="python is a prg lsanguage"
count=0
for ch in s:
    if ch=="a":
        count+=1
        print(count)

# 3.to check the given string is anagram or not

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if sorted(str1.lower()) == sorted(str2.lower()):
    print("Strings are Anagram")
else:
    print("Strings are not Anagram")


# 4.to reverse a given strin : python
s = "python"

rev = s[::-1]

print(rev)


# 5. hello how are you reverse a string

s = "hello how are you"

words = s.split()
rev = " ".join(words[::-1])

print(rev)


#krishna output:k|r|i|s|h|n|a.

s = "krishna"

print("|".join(s))

# 6. count a frequency of given string ex: programming p-1,r-2

s = "programming"

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print(freq)


# 7. to check the given string is palindrome or not s="mom"

s = "mom"

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")
    

# 8.input="HELLO" output="hello"

s = "HELLO"
result = ""

for ch in s:
    if 'A' <= ch <= 'Z':
        result += chr(ord(ch) + 32)
    else:
        result += ch

print(result)


# 9.input="hello" output="HELLO"
s = "hello"
result = ""

for ch in s:
    if 'a' <= ch <= 'z':
        result += chr(ord(ch) - 32)
    else:
        result += ch

print(result)

'''
