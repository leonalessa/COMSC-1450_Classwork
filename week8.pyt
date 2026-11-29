''''
lst=[0,1,2,3,4,5,6]
count=0
for i in lst:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1  
print(odd)
print(even)

def remove_duplicates(lst):
    unique_lst=[]
    for item in lst:
        if item not in unique_lst:
            unique_lst.append(item)
    return unique_lst
def main():
    numbers=[1,2,3,4,5,4,3,2,1]
    print("Original list:", numbers)
    result=remove_duplicates(numbers)
    print("List after removing duplicates:", result)
    '''

'''
listx=[1,2,3,4,5]
listy=[6,7,8,9,10]
listz=[]
listz=listx+listy
print("Merged list:",listz)
'''
'''
list=[1,2,3,4,5]
x=[11,12,13]
list.extend(x)
print(list)
y=list+x
print("Combined list:", y)
'''
'''
list=[-3,-2,-1,0,1,2,3]
positive=[]
neg=[]
for i in list:
    if i>0:
        positive.append(i)
    else:
        neg.append(i)
print("Positive numbers:", positive)
print("Negative numbers:", neg)
'''
'''
list=["stthomas","texas","cats","apple","banana"]
longer_than_4=[]
for item in list:
    if len(item) > 4:
        longer_than_4.append(item)
print("Strings longer than 4 characters:", longer_than_4)
'''
'''
list=[1,2,3,4,5]
squared_list=[x**2 for x in list]
print("Squared list:", squared_list)

def sum(*x):
  total=0
  for i in x:
    total=total+i
  return total
print(sum(1,2,3))
print(sum(1,2))
'''
'''
d={"name":"Sarah","age":27,"score":98}
print(d["name"])
print(d["age"])
d["name"]="dave"
print(d)
d["program"]="CS" #this can be added to your dictionary
print(d)
print(d.get("school","not found"))
'''
'''
d={"name":"Sarah","age":27,"score":98}
print(d)
d["program"]="CS"
print(d)
d.update({"age":17})
print(d)
d.update({"state":"Texas"})
print(d)
d.pop("score")  #this will remove the key-value pair with the key "score"
print(d)  
d.popitem()  #this will remove the last key-value pair added to the dictionary
print(d)
del d["program"]  #this will remove the key-value pair with the key "program"
print(d)
'''
'''
d={"name":"Sarah","age":27,"score":98}
print(d)
for i in d:   #this will tell you the keys in the dictionary
    print(d[i])  #this will print the values in the dictionary
for i in d.keys():
    print(i)
for i in d.values():
    print(i)
for k, v in d.items():
    print(k, v)
'''
#lab 8
'''
d={"apples":50,"bananas":30,"oranges":25}
d.update({"bananas":45})
d["mango"]="15"
d.pop("oranges")
print(d)
'''
'''
d={"apples":50,"bananas":30,"oranges":25}
def get_stock_value(stock_dict, stock_item):
    return stock_dict.get(stock_item, "not in stock")
print(get_stock_value(d, "bananas"))
print(get_stock_value(d, "grapes"))
'''
'''
values={"name":"alex","age":24,"role":"developer"}
key=["name","age","role"]
d=dict(zip(key,values))
print(d)
'''
'''
d={"sarah":58,"dave":30,"john":95}
for key, value in d.items():
    if value >50:
        print(f"{key} has a score greater than 50")
'''
'''
d={"A":1,"B":2,"C":3}
d2={}
for key, value in d.items():
    d2[value]=key
print(d2)   
'''
'''
default_settings={"theme":"light","font_size":12,"show_tips":True}
user_settings={"theme":"dark","font_size":14}
default_settings.update(user_settings)
print(default_settings)
'''
d={member:len(member) for member in ["Alice","Bob","Charlie"]}
for i in d:
    print(f"{i} has {d[i]} characters")
print(d)




