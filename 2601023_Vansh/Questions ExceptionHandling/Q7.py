# Q7. Write a program
# Write a driving-license eligibility program:

# Accept the user's age.
# If age is less than 18, raise a ValueError.
# Handle the exception and print an appropriate message.
# Otherwise, display Eligible for driving license.


# class Underage(Exception):
#     pass
# try:
#     age = int(input("Enter your age"))
#     if age<18:
#         raise Underage("Not Eligible to drive")
#     print("Eligible for driving license.")
    
# except Underage as e:
#     if age <18:
#         print(e)


try:
    age = int(input("Enter your age: "))
    if age<18:
        raise ValueError("Not eligible for driving license.")
    print("Eligible for driving license.")
except ValueError as e :
    print(e)
finally:
    print("Program completed")