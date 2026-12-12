# PART 1 - USER INPUT 
city = input("Enter your city name: ")
temp = float(input("Enter today's temprature in C: "))

# PAART 2 - IF STATEMENT
if temp > 35:
    print("Warning: I is  very hot today!")

# PART 3 - IF-ELSE 
if temp > 25: 
    print("Great day to go outside!")
else:
    print("Grab a jacket before you go out!")

# PART 4 - IF-ELIF-ELSE
if temp > 35:
    print("Weather: Scorching Hot")
elif temp > 25:
    print("Weather: Warm and Sunny")
elif temp > 15:
    print("Weather: Cool and Breezy")
else: 
    print("Weather: Cold - Stay warm!")

# PART 5 - DATETIME MODULE
import datetime
import calendar

now = datetime.datetime.now()
print("City:", city)

print (calendar.calendar(now.year))