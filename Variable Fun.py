# Variables Assignment - Variable Fun
# Author: Rasheed Steele

# 1) Multiply
a = int(input("Enter the first number to multiply: "))
b = int(input("Enter the second number to multiply: "))
mult_result = a * b
print("The answer to your query is", mult_result)

# 2) Division
x = int(input("Enter the numerator: "))
y = int(input("Enter the denominator: "))
div_result = x / y
floor_div_result = x // y
mod_result = x % y

print("The answer to your query is", f"{div_result:.8f}")
print("The answer to your query is", floor_div_result)
print("The answer to your query is", mod_result)

# 3) Addition
m = int(input("Enter the first number to add: "))
n = int(input("Enter the second number to add: "))
add_result = m + n
print("The answer to your query is", add_result)

# 4) Subtraction
p = int(input("Enter the first number: "))
q = int(input("Enter the number to subtract: "))
sub_result = p - q
print("The answer to your query is", sub_result)

# 5) Last line
print("Program written by: Rasheed Steele")