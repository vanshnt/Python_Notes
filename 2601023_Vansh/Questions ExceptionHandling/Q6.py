# Q6. Write a program
# Accept a number from the user.
# Convert it to an integer.
# Divide 100 by the number.
# Handle invalid input using ValueError.
# Handle division by zero using ZeroDivisionError.
# Print Calculation completed using finally.


try: 
    num = int(input("Enter a number: "))
    result = 100/num
    print(result)
except ValueError:
    print("ONly number is allowed")
except ZeroDivisionError:
    print("Division by zero is not allowed")
finally:
    print("Program complete")