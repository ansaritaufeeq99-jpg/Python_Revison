# Problems
'''1.Write a program to print multiplication table of a given number using for loop'''

n = int(input("Enter the number: "))
# for i in range(1,11):
#     print(f"{n} x {i} = {n * i}")

'''2.Write a program to greet all the person names stored in a list ‘l’ and 
which starts with S. l = ["Harry", "Soham", "Sachin", "Rahul"] '''

# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in l:
#     if i.startswith('S'):
#         print(f"Welcome {i}")

'''3.	Attempt problem 1 using while loop. '''
i = 1

while (i<=10):
    # result = i * 1
    print(f"{n} x {i} = {n * i}")
    i += 1

'''
i = 1
while (i<11):
    print(f"{n} x {i} = {n*i}")
    i += 1
'''