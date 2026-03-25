"""
    When we write a = 10
    most people think it as "Store 10 in a"

    BUT, in python -
    a = 10 means -> Create an object (10) in memory and make (a) reference it.

"""

a = 10
b = 20


"""
    Everything in python is an object -
        int
        float 
        string 
        list
        function 
        class 
        module
        True/False
        None
        
        everything is object 
"""
"""
    MEMORY MODEL
    
    ex - 
    a = 10
    b = a
    
    In memory - 
        a ------> 10
        b ------> 10
    
    Now if a = 20
    
        b ------> 10
        a ------> 20
        
"""
"""
    MUTABLE  VS  IMMUTABLE
    
    Mutable -> original object changes -> list, dict, set
    Immutable -> Original object remains same -> int, float, str, tuple

"""

# Mutable 

my_list = [1,2,3]
my_list_2 = my_list
my_list.append(4)
print(my_list, my_list_2, sep="\n") # Both my_list and my_list_2 change as they reference to the same object 

# Memory addresses
print(f"Memory address : \n my_list : {hex(id(my_list))} \n my_list_2 : {hex(id(my_list_2))}") # Exactly same

"""
In memory ->
    my_list -----> [1,2,3]
    my_list_2 -----> [1,2,3] (same object)
"""

# Immuatble 

age = 18
new_age = age
age += 2

print(f"age : {age} \n new age : {new_age}")

# checking the memory address
print(f"Memory address : \n age : {hex(id(age))} \n new_age : {hex(id(new_age))}") # Both are different


"""
    Identity Vs Equality

    '==' and 'is' 
    Use == to check if values are same
    Use (is) only for None, True, False ,and singleton objects (checks object reference)

"""

"""
    Python Interning -> Python reuses some objects to save memory
    
    Python caches integers from -5 to 256 to save memory
    
    ex - 
    a = 256
    b = 256
    print(a is b) -> True
    
    But,
    a = 257
    b = 257
    print(a is b) -> False
"""

"""
    To delete a variable -> we use (del) keyword
    
    Deletes the reference of the variable to the object but not the object immediately
    the object is deleted when its reference count = 0
    
"""

del a # this deletes the reference of a to 10


"""
    Best Practices -
    
    1) Compare with None -> is None 
    2) Copy a list -> copy()
    3) Large data -> Use generators
    4) Constants -> Use uppercase 
    5) String concat -> Use "".join()
    6) Large loops -> Use list comprehensions
    7) Membership test -> Use set
    
"""
