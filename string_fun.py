# functions related to string 
name = "sahil"
print(len(name))

print(name.endswith("ila"))  
print(name.startswith("sa"))  
print(name.capitalize())  # it will captilize the first letter 



'''
Basic string methods

len(s) → length of string

s.lower() → converts to lowercase

s.upper() → converts to uppercase

s.title() → first letter of each word capital

s.capitalize() → first letter capital

Checking methods (return True/False)

s.islower() → all lowercase?

s.isupper() → all uppercase?

s.isalpha() → only letters?

s.isdigit() → only digits?

s.isalnum() → letters + digits?

s.isspace() → only spaces?

Search & count

s.find("a") → index of first occurrence

s.index("a") → like find, but error if not found

s.count("a") → count of character/substring

s.startswith("Hi")

s.endswith("ok")

Replace & split

s.replace("old","new")

s.split() → split into list

s.split(",")

" ".join(list) → join list into string

Remove spaces

s.strip() → remove both side spaces

s.lstrip() → left spaces

s.rstrip() → right spaces

Formatting

s.format(name="Ali")

f"{name} is {age}"

👉 Exam tip (Class 10 / basics):
Most important = lower(), upper(), find(), replace(), split(), strip(), count()'''