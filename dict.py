# set always take unique valaue 
# empty set   e = set()
# empty dict   d = {}

#  


hindi = {
    'kon':'who',
    'Mai':'Me',
    'Madad': 'Help'
    }

# print(hindi.items()) 
# print(hindi.keys())
# print(hindi.values())
# hindi.update({"Sahayata":"Help"})
# print(hindi.get("Name"))
print(hindi["Name"])

'''Important methods
.item() output : dict_items([('kon', 'who'), ('Mai', 'Me'), ('Madad', 'Help')])
.keys()  output: dict_keys(['kon', 'Mai', 'Madad'])
.values() output : dict_values(['who', 'Me', 'Help'])
.update() output: {'kon': 'who', 'Mai': 'Me', 'Madad': 'Help', 'Sahayata': 'Help'}

Q. Here is the difference between these important for interview 

.get() output:  it get the value but if we are calling the value which is not avail in dict
it will print None instead of error

print(hindi["Name"]) it is not avail in dict so throw an error 
KeyError: 'Name'

 '''