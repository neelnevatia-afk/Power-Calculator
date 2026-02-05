base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent (power): "))

# Initialize result
result = 1

# Loop to multiply base exponent times
for i in range(exponent):
    result *= base

# Output the result
print(f"{base} raised to the power {exponent} is: {result}")
