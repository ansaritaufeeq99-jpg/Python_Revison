# What will be the length of following set s: 
# Important for interview
s = set() 
s.add(20) 
s.add(20.0)     
s.add('20')
print(len(s)) # length of s after these operations? 

# Why Python treats 20 (int) and 20.0 (float) as the same in sets:
'''
Python sets use hashing to store elements. 
Two elements are considered the same in a set if:
Their hash values are the same (hash(a) == hash(b))
They are equal (a == b)
'''
# Hash values
'''
hash(20)    # 20
hash(20.0)  # 20
Both int 20 and float 20.0 have the same hash value.'''
# equality check
'''
20 == 20.0  # True
Python considers the integer 20 equal to the float 20.0.
'''
# Set behavior
'''When you try to add 20.0 to a set that already contains 20:
Python checks the hash → same.
Python checks equality → True.
Since the element is considered a duplicate, it does not get added.'''


'''
'20' is a string:
20 == '20'  # False
hash(20) != hash('20')
So '20' is added as a separate element.
'''
