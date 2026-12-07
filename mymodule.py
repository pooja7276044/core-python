
#palindrome using module


'''def armstrong(n):
    temp = n
    digits = len(str(n))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp = temp // 10

    if total == n:
        return "Armstrong Number"
    else:
        return "Not Armstrong Number"'''


#    palindrome using module

def palindrome(n):
    original = n
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    if original == reverse:
        return "Palindrome Number"
    else:
        return "Not Palindrome Number"
