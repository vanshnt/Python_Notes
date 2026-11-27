# Q8. Write a program
# Create a custom exception named InsufficientBalanceError:

# Set balance = 10000.
# Accept a withdrawal amount.
# Raise your custom exception if withdrawal exceeds the balance.
# Otherwise deduct the amount and print the remaining balance.
# Handle your custom exception with except.

class InsufficientBalanceError(Exception):
    pass
balance = 10000
try:
    wit = int(input("Enter withdrawal amount: "))

    if wit > balance:
        raise InsufficientBalanceError("Withdrawal amount cant exceed balance amount!")
    balance = balance - wit
    print(balance)
except InsufficientBalanceError as e:
    print(e)
finally:
    print("Transaction completed!")