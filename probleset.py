#  Write a python program to display a user entered name followed by Good
# Afternoon using input () function

# user = input("Enter your name : ")
# print(f"Good Afternoon {user}")


# Write a program to fill in a letter template given below with name and date
'''
letter = "Dear <|Name|>, You are selected! <|Date|>"

"name = input("Enter your name : ")
date = "12-Decemeber-2025"
print(f"Dear {name} You are selected ! on {date} ")
"
# another best way 

print(letter.replace(" <|Name|>" , 'Sahil').replace("<|Date|>","12-Decemeber-2025"))
#  we make  a chain of .replace()
 
'''

# 3. Write a program to detect double space in a string
'''name  = "Sahil   Ansari"
print(name.find("  "))   # we can use it to find double spaces or to locate the str from parrent string 
print(name.find("hi"))
'''
# 4. Replace the double space from problem 3 with single spaces
'''name  = "Sahil   Ansari"
print(name.replace("  ", " "))
print(name.replace("  ", ":"))
'''
# 5. Write a program to format the following letter using escape sequence characters.
letter = "Dear Harry,\n\t This python course is nice.\n Thanks!"
print(letter)



#  String are immutable 
