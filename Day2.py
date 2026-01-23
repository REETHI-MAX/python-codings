# SECTION 4-OPERATORS
# PERFORM ALL ARITHMETIC OPERATIONS ON TWO NUMBERS
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))

print("ADDITION:",a+b)
print("SUBTRACTION:",a-b)
print("MULTIPLICATION:",a*b)
print("DIVISION:",a/b)
print("FLOOR DIVISION:",a//b)
print("MODULUS:",a%b)
print("EXPONENETIATION:",a**b)
# CHECK WHEATHER A NUMBER IS ODD OR EVEN
num=int(input("Enter a number:"))
if num % 2 == 0:
 print("Even number")
else:
 print("odd nnumber")
#  FIND THE LARGEST OF TWO NUMBERS
x=int(input("enter the first number:"))
y=int(input("enter the second number:"))
if x>y:
 print("x is larger the y")
elif x<y:
 print("x is smaller than y")
else:
 print("Both are the same")
