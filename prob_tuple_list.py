# Write a program to store seven Fruits in a list entered by the user.
'''Fruits = []
F1 = int(input("Enter the list of Fruits :" )
Fruits.append(F1)
F2 = int(input("Enter the list of Fruits :" )
Fruits.append(F2)
F3 = int(input("Enter the list of Fruits :" )
Fruits.append(F3)
F4 = int(input("Enter the list of Fruits :" )
Fruits.append(F4)
F5 = int(input("Enter the list of Fruits :" )
Fruits.append(F5)
F6 = int(input("Enter the list of Fruits :" )
Fruits.append(F6)
F7 = int(input("Enter the list of Fruits :" )
Fruits.append(F7)
print(Fruits)
 '''

# using loop 
'''for i in range(7):
    fruit = int(input(f"Enter the list of Fruits {i +1} :")
    Fruits.append(fruit)

print("Your Fruits list is : ", Fruits)'''

# Using while loop 
'''i = 0
while i < 7:
    fruit = int(input(f"Enter the list of Fruits {i +1} :")
    Fruits.append(fruit)
    i += 1     # incerese count 
print("Fruits list :",Fruits)'''

# using Function 
'''def list():
    Fruits = []
    i = 0
    while i < 7:
        fruit = int(input(f"Enter {i+1}:")
        Fruits.append(fruit)
        i += 1
    return Fruits
fruit_list = list()
print("Your Lists: ", fruit_list)'''

'''def get_fruits(n):
    Fruits = []
    i = 0 
    while i < n:
        fruit = int(input(f"Enter fruit {i+1}: ")
        Fruits.append(fruit)
        i += 1
    return Fruits
user = int(int(input("How many Fruits do you want to add in the cart : "))
List = get_fruits(user)
print("Your order : ",List)'''

'''def f_l(n):
    for i in range(n):
        fruit = int(input(f"Enter fruit {i+1}: ")
        Fruits.append(fruit)
    return Fruits
customer = int(int(input("How many Fruits do you want to store? "))
ordered_list = f_l(customer)
print("Your list are ready : ", ordered_list)'''


# wirte a programm to accept the marks of 6 students and display in sorted manner.

Fruits = []
F1 = int(input("Enter the list of Fruits :" ))
Fruits.append(F1)
F2 = int(input("Enter the list of Fruits :" ))
Fruits.append(F2)
F3 = int(input("Enter the list of Fruits :" ))
Fruits.append(F3)
F4 = int(input("Enter the list of Fruits :" ))
Fruits.append(F4)
F5 = int(input("Enter the list of Fruits :" ))
Fruits.append(F5)
F6 = int(input("Enter the list of Fruits :" ))
Fruits.append(F6)
F7 = int(input("Enter the list of Fruits :" ))
Fruits.append(F7)
Fruits.sort()
print(Fruits)

