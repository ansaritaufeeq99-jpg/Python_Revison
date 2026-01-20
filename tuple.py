# a = (1,24,45,66)
# a = (1)  # this int 
# a = (1,) # this is tuple only 1 element 
# a = ()   # empty tuple 
'''print(a)
print(type(a))'''

#  Tuple is immutable we cannnot change the tuple   but can create another tuple
#  fron existing one  add, or remove its elements directly. But you can create a 
# new tuple based on an existing one, which is often how we “modify” tuples in practice.


# Trying to change a tuple element (not allowed)
'''T = (1,2,4)
T[0] = 10'''
 
#  T[0] = 10
#     ~^^^
# TypeError: 'tuple' object does not support item assignment


# Creating a new tuple from an existing one
t = (3,5,7)
'''new_t = t + (45,)
print(new_t)          # Add an element by creating a new tuple

Output : (3, 5, 7, 45)'''

# Replace an element by slicing and combining 
N_T = (22,) + t[1:]
print(N_T)

