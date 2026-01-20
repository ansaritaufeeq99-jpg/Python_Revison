#  Some important methods of tuple 
# t = (3,5,7,5,"sahil","sahil",8,9)
# 1. count()  checks how many times the the elements appears in the tuple
'''
Num = t.count("sahil")
print(t)

'''
# 2. index() will return the index of first occurrence of value in t.
'''
print(t.index(5))    # output : 1 
print(t.index(5,2))     # Output : 3
# prvides the index of 1st and 2nd occurance value in t 

'''

'''
Why Only Two Methods?
- Tuples are immutable, meaning you cannot add, 
  remove, or change elements once created.
- Because of this, methods like append(), remove(), or sort()
   (which exist for lists) are not available for tuples.
- Instead, tuples focus on searching and counting elements.

'''

t = (5, 1, 9, 3)
'''print(len(t))
print(max(t))
print(min(t))
print(sorted(t))
print(sum(t))'''

# How can we covert the tuple into list
lst = list(t)
print(lst)
print(type(lst))
print(type(t))

