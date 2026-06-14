number = int(input("enter a number to do its power"))
power = int(input("enter the power"))
result = 1
for i in range(power):
    result = result * number
print(number,"to the power of",power,"is", result)