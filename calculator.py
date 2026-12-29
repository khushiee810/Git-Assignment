
print("----- SIMPLE CALCULATOR -----")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\n1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("\nEnter your choice: "))

if choice == 1:
    print("Result:", a + b)

elif choice == 2:
    print("Result:", a - b)

elif choice == 3:
    print("Result:", a * b)

elif choice == 4:
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Result:", a / b)

else:
    print("Invalid choice")
print("Calculator updated using GitHub")
print("New calculator version")