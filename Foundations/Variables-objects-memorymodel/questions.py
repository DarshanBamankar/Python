# Question 1

a = [1,2,3]
b = a
b += [4,5]

print(a) # [1, 2, 3, 4, 5]
print(b) # [1, 2, 3, 4, 5]

"""
    Lists are mutable. Here a and b reference to the same object in the memory. Therefore modifications will reflect on both.
"""

# Question 2

c = (1,2,[3,4])
c[2].append(5)
print(c) # (1, 2, [3, 4, 5])

"""
    Tuples are immutable but the tuple c stores a list in it and lists are mutable so we can change it.
"""

# Question 3

def func(x=[]):
    x.append(1)
    return x

print(func()) # [1]
print(func()) # [1,1]
print(func()) # [1,1,1]

"""
    Reason -> Python evaluates the default args for function ONLY ONCE when the function is created.
    not everytime the function is called.
    
    ex - def func(x=[]) -> python creates the x = [] and uses the same object (x) in each func() call and as the list are mutable the changes persists as different object is not created.
"""


