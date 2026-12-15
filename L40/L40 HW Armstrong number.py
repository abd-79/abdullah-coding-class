# TAKE INPUT FROM THE USER
num = int(input("Enter a number: "))

#  INITIALIZE SUM
sum = 0

# TOTAL DIGIT
pow = len(str(num))

# FIND THE SUMOF CUBE OF EACH DIGIT
temp = num

while temp > 0:
    digit = temp % 10 # getting the reminder of the division
    sum = sum + digit ** pow # calculate each digit to the power of total digit and then add it to the sum
    temp = temp // 10 # floor division (the result is required without decimal value)

# DISPLAY THE RESULT 
if num == sum:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not an Armstrong number")