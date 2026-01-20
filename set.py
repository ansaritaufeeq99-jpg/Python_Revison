# empty set     e = set()
# set = {}  empty dictionary 
# properties
# 1. set is unordered  if you wnat to print inorder then use LISt
# 2. Sets are unindexed = > Cannot access the elements by index 
# 3.  there is no way to change items in sets   "immutable "
# 4. Sets cannot contan duplicate values
'''
s = {1,23,4,5,6,66,73,2,0,"Sahil"} '''
# print(s,type(s))
# {0, 1, 66, 2, 4, 5, 6, 73, 'Sahil', 23} <class 'set'>

# Methods 
'''s.add(786)
print(s)'''
# {0, 1, 66, 2, 4, 5, 6, 73, 786, 23, 'Sahil'}

# Operations on Sets 
s = {1,2,3,4}
'''
==>len()
print(len(s)) # out: 4
==>.remove()  Update the set s and removes 8 from s
s.remove(4)
print(s) # out : {1, 2, 3}
==>.pop() Removes a random  elemenet from the set and return the element removed 
s.pop()
print(s)   # out : {2, 3, 4}

'''
# Union
s = {1,45,6,7,8}
t = {1,6,8,9}
# print(s.union(t))   # out : {1, 6, 7, 8, 9, 45}   
# print(s.intersection(t))  # out : {8, 1, 6}

print(s-t)  # out: {45, 7}

# Subset : 
'''
For s to be a subset of t, every element in s must also be in t.
s has elements: 1, 45, 6, 7, 8
t has elements: 1, 6, 8, 9
45 and 7 are in s but not in t → so s is not a subset of t.

empty = set()
print(empty.issubset(a))  # True, empty set is subset of any set

A set A is a superset of set B if A contains all elements of B.
In other words, B is a subset of A.

A = {1, 2, 3, 4}
B = {2, 3}

# Check if A is a superset of B
print(A.issuperset(B))  # True


'''
print(s.issubset(t))  # False 

