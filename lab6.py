'''file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class.txt", "r")
content=file.read()

print(content)

from unicodedata import name


file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class.txt", "w")
file.write("hello,python!\n")
file.write("new line\n")
file.write("2026\n")
file.write("UST\n")
file.close()'''
'''

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "a")
file.write("hdfdgfd\n")
file.close()

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "r")
total=0
for i in file:
    
    total=total+int(i)
avg=total/c
print(avg)

file.close()

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "r")
total=0
count=0
for i in file:
    total=total+int(i)
    count+=1
avg=total/count if count > 0 else 0
print(avg)

file.close()

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "r")
total=0
count=0
for i in file:
    total=total+int(i)
    count+=1
avg=total/count if count > 0 else 0
print(avg)

file.close()

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "r")
total=0
count=0
for i in file:
    total=total+int(i)
    count+=1
else avg=total/count if count > 0 0
print(avg)

file.close()

file=open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "r")
total=0
for i in file:
    if i % 2==0:
        total=total+int(i)
print(total)
file.close()

for i in file:

def find_first(limit):
  x = 1
  while x < limit:
    if x % 7 == 0:
      return x

    x += 1

def increment(x):
    if x >0:
        return x ** 3

    else:
    return x

with open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class.txt","r")as file:

  with open("C:\\Users\\aglya\\OneDrive\\Documents\\COMSc 1450\\COMSC-1450_Classwork\\week 1\\week 6\\week7\\class2.txt", "w") as outfile:
    for i in file:
      outfile.write(i.upper())
'''
from fractions import Fraction


for fractions import Fraction
x=Fraction(1,5)
y=Fraction(3,4)
print(x+y)

x=[]
total=0
for i in range (5):
  n=int(input("enter a number: "))
  x.append(n)
  total= total+n

print(total)

lab 7:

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