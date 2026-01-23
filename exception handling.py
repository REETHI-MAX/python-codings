# a = 10
# b = 0

# try:
#     result = a / b
#     print(result)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except ValueError:
#     print("Please enter a valid input")

# else:
#     print("Calculation successful")

# finally:
#     print("Operation completed")

# Write to file
with open("data.txt", "w") as file:
    file.write("hello python")

# Read from file
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
