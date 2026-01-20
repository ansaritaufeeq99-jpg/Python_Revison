#Can you change the values inside a list which is contained in set S?  
# s = {8, 7, 12, "Harry", [1,2]} 
s = {8, 7, 12, "Harry", (1,2)} 
print(s,type(s))

# ==>
# Cannot change because set cannot perform indexing 
# Reason:
# 1.We cannot include the lsit in sets 
# 2.if we could then also we could not chnage the vvlaue by 
# performing idexing 


# if we try to run this code will get an error 
#   File "c:\Users\admin\python_scratch _harry_revision\chap3\prob9.py", line 2, in <module>
#     s = {8, 7, 12, "Harry", [1,2]} 
#         ^^^^^^^^^^^^^^^^^^^^^^^^^^
# TypeError: unhashable type: 'list'



# 1 . Sets can only contain hashable elements

# In Python, all elements of a set must be immutable and hashable.
# Immutable types: int, float, str, tuple (if all elements are hashable)
# Mutable types: list, dict, set → cannot be added to a set.

# 2.What happens with [1,2]?

# A list is mutable → it is unhashable.
# If you try to run the above code:
# So Python won’t even let you create the set.

# 3. Can you change a list inside a set?

# Trick question: you can’t, because lists cannot exist
# inside sets at all.
# If somehow you used a tuple containing a list, like this:

# s = {8, 7, 12, "Harry", (1,2)}

# Here (1,2) is a tuple, which is hashable → allowed.
# But tuples are immutable, so you cannot change their values either.
# There’s no direct way to store a mutable list in a set.

# Sets can only hold immutable items → numbers, strings, tuples.
# Lists cannot go inside sets, so you cannot change a list in a set