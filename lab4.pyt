'''
import math as m

x1, y1 = 3, 5
x2, y2 = 7, 8

distance = m.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("Distance:", distance)
'''
'''
import math


degrees = float(input("Enter an angle in degrees: "))


radians = math.radians(degrees)

sine_value = math.sin(radians)
cosine_value = math.cos(radians)


print("Angle in radians:", radians)
print("Sine:", sine_value)
print("Cosine:", cosine_value)
'''
'''
import random


die1 = int(random.random() * 6) + 1
die2 = int(random.random() * 6) + 1
total = die1 + die2


token = random.choice("ABCDEF")


steps = random.randrange(10, 51, 10)


print("Die 1:", die1)
print("Die 2:", die2)
print("Total:", total)
print("Player Token:", token)
print("Step Value:", steps)
'''
from tkinter.filedialog import test


Define a function named show_welcome_banner. The function
should receive no arguments. Inside the function body, use print()
statements to display a boxed message like this:
***************************
Welcome to Python Programming!
***************************
Call your function three times in a row at the bottom of your script
to test it.