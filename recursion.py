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











