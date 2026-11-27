# 6. Thread arguments: Write a function display_student(name, roll_number) 
#    that prints a student's name and roll number. Run it in a thread by passing arguments using args.

import threading
import time

def display(name, roll_no):
    print(f"Name: {name}\nRoll No: {roll_no}")

t1= threading.Thread(target=display, args=("Vansh", 23))
t2= threading.Thread(target=display, args=("Atharv", 56))

t1.start()
t2.start()

