# Write a program to print yes when the age entered by the user is 
# greater than or equal to 18. 

'''age = int(input("Enter your age : "))
if age >= 18:
    print("yes")
else:
    print("No")'''


#Write a program to find the greatest of 4 numbers entered by the user.
# print("Using conditional statements")
num1 = int(input("Enter the number : "))
num2 = int(input("Enter the number : "))
num3 = int(input("Enter the number : "))
num4 = int(input("Enter the number : "))

if (num1>num2 and num1>num3  and num1>num4):
    print(f"Greatest Number is : {num1}")
elif (num2>num1 and num2>num3  and num2>num4):
    print(f"Greatest Number is : {num2}")
elif (num3>num1 and num3>num2  and num3>num4):
    print(f"Greatest Number is : {num3}")
elif (num4>num1 and num4>num2  and num4>num3):
    print(f"Greatest Number is : {num4}")

'''
greatest = num1
if num2 > greatest:
    greatest = num2
if num3 > greatest:
    greatest = num3
if num4 > greatest:
    greatest = num4

print(f"Greatest Number is {greatest}")'''



# Method 2 without using conditional statements
'''print("Without using conditional statements") 
greatest = max(num1,num2,num3,num4)
print(f"Greatest Number is {greatest}")'''