# Combined Program: Factorial + Math Module Calculations
import math

# ---------- Task 1: Factorial Function ----------
def factorial(n):
    """Function to calculate factorial of a number"""
    if n < 0:
        return "Factorial not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

# Factorial calculation from user input
print("=== Task 1: Factorial Calculation ===")
num1 = int(input("Enter a number to calculate its factorial: "))
print(f"The factorial of {num1} is: {factorial(num1)}\n")

# ---------- Task 2: Using Math Module ----------
print("=== Task 2: Math Module Calculations ===")
num2 = float(input("Enter a number: "))

# Square root
sqrt_val = math.sqrt(num2)

# Natural logarithm (log base e) - valid only for positive numbers
if num2 > 0:
    log_val = math.log(num2)
else:
    log_val = "Not defined for zero or negative numbers"

# Sine of the number (in radians)
sine_val = math.sin(num2)

# Display results
print(f"\nResults for number {num2}:")
print(f"Square root: {sqrt_val}")
print(f"Natural logarithm: {log_val}")
print(f"Sine (radians): {sine_val}")
