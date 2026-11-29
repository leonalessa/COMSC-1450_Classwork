

x=[1,2,3,4,5]
total=0
for i in x:
 
  total=total+i
  
print(total/len(x))

x=[1,2,3,4,5]
min=x[0]
for i in x:
  if min>i:
    min=i
print(min)