# - Indexing → Access elements by position
t = (10,20,30,40,50)
T = (60,70)
print(t[0])
# slicing --> Ectract a range of elements 
print(t[1:4])
# - Concatenation → Combine two tuples
print(t +T)
# - Repetition → Repeat elements
R = (786,7)
print(R * 3)  #  out: (786, 7, 786, 7, 786, 7)

# - Membership → Check if an element exists
M = (10,20,30,40,50)
print(40 in M)
print(29 in  M)
print(29 not in  M)
print(10 not in  M)



# Important Notes:  Tuple has only two  built in methods 
# Tuple is immutable  
