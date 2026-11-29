print("hello")
print(type(45))
print(type(45.98))
print(type("ok"))

print(5+6)
print("hello "+"python")
print("hello "+str(2026))


x= "3.5"
y= float(x)
int(y)
print (y)
print (type(y))

x=5
y=5
z=5
x=y=z=5
print(z)

a=1
b=2
c=3
a,b,c = 1,2,3

price = 78.5689

print(round(price,2))

print("welcome to the phython class\nfall\n2026")

print("Name\tage\gpa")

print("Hello to the\"UST\"")
print('hello"UST"2026')
print(1,5,8,9,sep="%") 1%5%8%9
print("welcome",end=" ")  39,40 on the same line
print("2026")
print("welcome",end="\n ") 41,42 on different lines

print("2026")

print(float(score) + 5.0)
num1=int(input("Enter a num:"))
num2=int(input("Enter a num:"))

total= num1+num2

print("The total is", total)
x=32
y=("sarah")
z=3.5

print(type(x))
print(type(y))
print(type(z))

f_name=input("Enter your first name")
l_name=input("Enter your last name")
print("Hello"f_name,","l_name)

INPUT:
x=("C:\\User\\rick\\Documents")
print(x)
y='''---SYSTEM MENU---
1. Open File
2. Save File'''
print(y)
z= 'The professor said, \'Make sure you escape matching quotes!\''
print(z)

OUTPUT:

C:\User\rick\Documents
---SYSTEM MENU---
1. Open File
2. Save File
The professor said, 'Make sure you escape matching quotes!'

INPUT:
l=float(input("enter the length of the rec: "))
w=float(input("enter the width of the rec: "))
area=l*w

print("The area of rec is", area)

OUTPUT:
enter the length of the rec: 2.5
enter the width of the rec: 1.5
The area of rec is 3.75

INPUT:
n=input("enter name: ")
mb=float(input("enter monthly budget: "))
dfc=float(input("enter daily food cost: "))
m=dfc * 30
r=mb-m
print("---BUDGET SUMMARY---")
print(name,"| Food:", m , "| Remaning:", r)

OUTPUT:
 enter name: alex
enter monthly budget: 500
enter daily food cost: 10.50
---BUDGET SUMMARY---
alex | Food: 315.0 | Remaning: 185.0

INPUT:
seconds=7800
hrs=seconds // 3600
print(hrs)
sec=seconds % 3600
print(sec)
min=sec//60
print(min)
sc=sec%60
print(sc)
print(hrs,sec,sc)

OUTPUT:
2
600
10
0
2 600 0

INPUT:
r=input("enter radius")
Pi=3.14159
area=Pi*r**2
print(area)

INPUT:
C=float(input("enter celcius: "))
print(C)
F= (C*(9/5)+32)
print(F)

INPUT:
x=float(input("enter number 1:"))
y=float(input("enter number 2:"))
z=float(input("enter number 3:"))
total= (x+y+z)/3
average=(total)
print=("average",total)
OUTPUT:
Enter number 1: 10
Enter number 2: 20
Enter number 3: 30
average 20.0

INPUT:
p=float(input("enter original price:"))
d=float(input("enter discount:"))
t=float(input("enter tax:"))
discount_amount=price*discount/100
price_after_discount=price-discount_amount
tax_amount=price_after_discount* tax /100
final_price=price_after_discount-tax_amount

INPUT:
score=70
if(score>=60):
    print("pass")
    print("congratulation")
print("The End")
OUTPUT
pass
congratulation
The End

input:
for i in range(5):
  x=int(input("Enter your grade:"))
  if(x>50):
    print('passed')
  else:
    print('fail')

output:
Enter your grade:70
passed

input:
sum=0
for i in range(6):
  x=int(input("Enter your grade:"))
  sum=sum+x
average=sum/6
print(average)
    
output:
Enter your grade:70
Enter your grade:80
Enter your grade:90
Enter your grade:85
Enter your grade:75
Enter your grade:95
85.0

input:
x="houston"
for i in x:
  print(i)
output:
h
o
u
s
t
o
n

input:
count=0
word="Houston"

for i in word:
  if(i=="o"):
    count= count+1

print(count)
output:
2

input:
count=0
word="Maple Tree"

for i in word:
  if(i in"AaEeIiOoUu"):
    count= count+1

print(count)
output:
4

input:
for i in range(4):
  print("ust")
  for i in range(3):
    print("*",end="")
  print()
output:
ust
***
ust
***
ust
***

input:
for i in "CatXDog":
  if i =="X":
    break
  print(i)

output:
c
a
t

input:
for i in range(6):
  for j in range(i+1):
    print(j, end="")
  print()
output:
0
01
012
0123
01234
012345

x=int(input("enter score:"))
if x>0 and x<=100:
  elif(x>=70):
    print("F")
  elif(x<=70 and x>=79):
    print("C")
  elif(x<=80 and x>=89):
    print("B")
  elif(x<=90):
    print("A")
else:
  print("Invalid Score")