# For loops
# range()
# The range() function in python is used to generate a sequence of number. 
# We can also specify the start, stop and step-size as follows: 
# range(start, stop, step_size) 
# step_size is usually not used with range() 

'''# eg  1 to n'''
# n=7
# for i in range(n):
#     print(i)

'''# Print 0 to 6   that means it works as 1 to n-1
'''
# List = [1,2,3,4]
# for i in List:
#     print(i)
# else:
#     print("done")

''' THE BREAK STATEMENT '''   
'''
'break' is used to come out of the loop when encountered. 
It instructs the program to  exit the loop now. 
'''
# for i in range(80):
#     print(i)
#     if(i==4):
#         break


''' THE CONTINUE STATEMENT '''
'''
'continue' is used to stop the current iteration of the loop 
and continue with the next one.
It instructs the Program to “skip this iteration”. 
'''
for i in range(4):
    # print("Printing")
    if (i==2):
        continue
    print(i,end="")
# if i is 2, the iteration is skipped  
# Output : 0 1 3      

'''PASS STATEMENT '''
# pass is a null statement in python. 
# It instructs to “do nothing”. 

lst = [1,2,3]
for i in lst:
    pass
# Out: No output and no error