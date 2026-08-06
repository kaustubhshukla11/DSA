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


# One single function for reversing string/array recursively

def rev_recursive(seq, l=0, r=None):
    # Convert string to list for mutability
    is_string = isinstance(seq, str)    #isinstance is a built‑in Python function used to check whether an object belongs to a particular type (class).
    if is_string:
        seq = list(seq)
    
    if r is None:
        r = len(seq) - 1
    
    # Base case
    if l >= r:
        return ''.join(seq) if is_string else seq
    
    # Swap using arithmetic if numeric, else normal swap
    if isinstance(seq[l], int) and isinstance(seq[r], int):
        seq[l] = seq[l] + seq[r]
        seq[r] = seq[l] - seq[r]
        seq[l] = seq[l] - seq[r]
    else:
        seq[l], seq[r] = seq[r], seq[l]
    
    # Recurse inward
    res = rev_recursive(seq, l + 1, r - 1)
    return ''.join(res) if is_string else seq

# Examples
print(rev_recursive([1, 2, 3, 4]))   # [4, 3, 2, 1]
print(rev_recursive("hello"))        # "olleh"

#Sort Recursively

def sort(n:list,i=0):
    r = i+1
    if r==len(n)-1:
        return True

    if n[i]>n[r]:
        return False

    return sort(n,i+1)

print(sort([1,2,4,3,5]))

#Recursive Linear Search
def linearSearch(n:list,target,l=0):
    if len(n) == 0:
        return "Empty Search Space"
    
    if l>len(n)-1:
        return "Not Found"

    if n[l]==target:
        return f"Element Found at {l}"

    return linearSearch(n,target,l+1)

print(linearSearch([1,2,3,4,5],4))
print(linearSearch([1,2,3,4,5],8))
print(linearSearch([1],1))


#Recursive Binary Search
def binarySearch(n:list,target,l=0,r=None, original=None):
    # Keep a copy of the original list for index lookup
    if original is None:
        original = n[:]
        n = sorted(n)

    if r == None:
        r = len(n)-1
    mid = l+(r-l)//2

    if n[mid] == target:
        idx = original.index(target)
        return f"Element Found at {idx}"

    if l>=r:
        return "Element not Found"

    if n[mid]>target:
        return binarySearch(n,target,l,mid-1,original) 
    else:
        return binarySearch(n,target,mid+1,r,original)

print(binarySearch([3,4,1,2,1],4))


# First Occurence using Recursive Binary Search
def first_occ(arr,target):
    return helper(arr,target,0,len(arr)-1,-1)
def helper(arr,target,l,h,ans):

    if l>h:
        return ans
    mid = l+(h-l)//2
    if arr[mid]==target:
        return helper(arr,target,l,mid-1,mid)
    if arr[mid]<target:
        return helper(arr,target,mid+1,h,ans)
    else:
        return helper(arr,target,l,mid-1,ans)

print(first_occ([2,4,4,4,6],4))

# First Occurence iterative approach
def first(arr,target):
    l = 0
    h = len(arr)-1
    ans = -1
    while l<=h:
        n_mid = l+(h-l)//2
        if arr[n_mid] == target:
            ans = n_mid
            h = n_mid-1
        elif arr[n_mid]<target:
            l = n_mid+1
        else: 
            h = n_mid-1
    return ans
print(first([2,4,4,4,6],4))


# Last Occurence of a number using Recursive Binary Search

def last(arr,target):
    return helper_last(arr,target,0,len(arr)-1,-1)

def helper_last(arr,target,l,h,ans):
    mid = l+(h-l)//2
    if l>h:
        return ans
    if arr[mid]==target:
        return helper_last(arr,target,mid+1,len(arr)-1,mid)
    if arr[mid]>target:
        return helper_last(arr,target,l,mid-1,ans)
    else:
        return helper_last(arr,target,mid+1,len(arr)-1,ans)

print(last([2,4,4,4,6],4))


#------------------------String Recursion-----------------------------#

#remove duplicates from string recursively

#  "abbba"

def remove_duplicates(s: str, i: int = 0, seen=None) -> str:
    if seen is None:
        seen = set()
    
    if i == len(s):
        return ''.join(seen)
    
    seen.add(s[i])
    return remove_duplicates(s, i + 1, seen)


# above string not keeps the order of the string intact, for that let's use a result string which keeps track of string at every call

def rem_dup(s:str, i:int = 0,seen =None,result="")->str:
    if seen is None:
        seen = set()

    if i == len(seen):
        return result

    if s[i] not in seen:
        seen.add(s[i])
        result +=s[i]

    return rem_dup(s,i+1,seen,result)


# without extra space, recursive keeping order intact
def remove_duplicates_recursive(s: str, i: int = 0) -> str:
    if i == len(s):
        return ""
    
    # check if s[i] appeared before in prefix
    for j in range(i):
        if s[i] == s[j]:
            return remove_duplicates_recursive(s, i + 1)
    
    return s[i] + remove_duplicates_recursive(s, i + 1)

print(remove_duplicates_recursive("banana"))  # Output: "ban"



#SKip Characters  

skip = set("al") #set only takes one iterable arg here "al" will convert to -> {"a", "l"}

def sch(s:str,res=""):
    for char in s:
        if char not in skip:
            res+=char
        else:
            continue
    return res

def schr(s:str,i = 0):
    if i == len(s):
        return ""

    if s[i] in skip:
        return schr(s,i+1)

    else:
        return s[i] + schr(s,i+1)    # curr + recursive func  

print(sch("apple"))
print(schr("apple"))


# reverse a string recursively

def strrev(s:str,i=0)->str:
    if i == len(s):
        return ""
    strrev(s,i+1)
    print(s[i])

strrev("abcde")
    




        

