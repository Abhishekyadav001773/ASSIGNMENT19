# Write a python program to convert two lists into a dictionary in a way that item from
# list1 is the key and item from list2 is the value.

list1=["name","Age","Gender"]

list2=["abhishek",23,"Male"]

dict_item= dict(zip(list1,list2))
print (dict_item)