# 6.Create an empty dictionary.
# Allow 4 friends to enter their favorite language 
# as value and use key as their names.
# Assume that the names are unique. 


Dict = {}
Name= input("Enter the Friends name: ")
Lang = input("Enter the language name: ")
Dict.update({Name:Lang})
Name= input("Enter the Friends name: ")
Lang = input("Enter the language name: ")
Dict.update({Name:Lang})
Name= input("Enter the Friends name: ")
Lang = input("Enter the language name: ")
Dict.update({Name:Lang})
Name= input("Enter the Friends name: ")
Lang = input("Enter the language name: ")
Dict.update({Name:Lang})

print(Dict)
# if name appears as duplicate 
# Output : {'Sahil': 'Python', 'Tanzil': 'C'}  

# if name appears as unique
# Output :
# {'Sahil': 'Java', 'Tanzil': 'Python', 'Maroof': 'C', 'Rahim': 'C++'}
 