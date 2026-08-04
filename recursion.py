# Print number 1 -> n recursively

def nums(n:int):
    if n==0:
        return 
    print(n)
    nums(n-1)

# Print number reverse order n->1 recursively

def nums(n:int):
    if n==0:
        return 
    nums(n-1)
    print(n)

nums(5)

# factorial
def fact(n:int)->int:
    if n == 1:
        return 1   
    ans = n * fact(n-1)
    return ans
x = fact(5)
print(x)


# Product of n recursively
def exp(x:int,pow:int)->int:
    if pow == 0:
        return 1
    return x * exp(x,pow-1)
print(exp(2,3))


# Sum of Digits resursively

def sumofDigits(n:int)->int:
    if n%10 == n:
        return n 
    return n%10 + sumofDigits(n//10)
print(sumofDigits(132))

# Check Palindrome recursively
def palin(n:str, l:int, r:int)->bool:
    if l>=r:
        return True  
    if n[l]==n[r]:
        return palin(n,l+1,r-1)
    else:
        return False

#Palindrome Check string Version recursively

def is_palindrome(s: str) -> bool:
    if len(s) <= 1:   # base case: empty or single char
        return True
    if s[0] != s[-1]: # mismatch at ends
        return False
    return is_palindrome(s[1:-1])  # peel ends, recurse on middle


#Reverse String Recusrively

def reverse(s):
    if len(s) == 0:   # base case: empty string
        return ""
    return reverse(s[1:]) + s[0]   # peel off first char, recurse on rest

#Reverse an array recursively
def rev(n: list) -> list:
    l, r = 0, len(n) - 1
    while l < r:
        n[l] = n[l] + n[r]
        n[r] = n[l] - n[r]
        n[l] = n[l] - n[r]
        l += 1
        r -= 1
    return n

print(rev([1,2,3,4]))