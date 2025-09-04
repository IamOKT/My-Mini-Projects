def add(w, x, y, z):
    return w+x+y+z
def subtract(w,x, y, z):
    return w-x-y-z
def multiply(x, y, z):
    return (x*y) -z
def divide (x, y,):
    if y == 0:
        return "Error : Division by Zero"
    return x/y

print("=== Simple calculator === ")
print("Choose Operation: ")
print("1. Add(+)")
print("2.Subtract(-)")
print("3. Multiply(*)")
print("4. Divide(/)")

op = input("Enter your choice (+, -, *, /): ")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
#Will only ask for 3rd and 4th values when needed
c = 0   
if op in ['+', '-', '*']:
    c= float(input("Enter third number: "))   #For three value operations 
    d = float(input("Enter fourth number: "))   #For four value operations 

if op == '+':
    result = add(a, b, c, d)
elif op == '-':
    result = subtract(a, b, c, d)
elif op == '*':
    result = multiply(a, b, c)
elif op == '/':
    result = divide(a, b)
else:
    result = "Invalid operator"

    #For a neat result, rounded up to whatever decimal places 2,3,4.
if isinstance(result, (int, float)):
    result = round(result, 2) #rounded up to 2 decimal places
    result =  int(result) if result.is_integer() else result
print("Result:", result)