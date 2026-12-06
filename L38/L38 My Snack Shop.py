# PART 1 - TYPES OF DATA
snack_name = "Chips"  # str - text
price  =1.50 #float - decimal
quantity = 10 # int - whole number
is_available = True # bool - True or False

print("snack:", snack_name)
print("Price: $", price)
print("In Stock:", quantity)
print("Available?", is_available)

print()

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))
print()

# PART 2 - AIRTHEMATIC OPERATIONS
total = price * quantity
print("Total value: $", total)
print("Sale price: $", price - 0.25)
print("Double stock:", quantity * 2)
print()

# PART 3 - COMPARISION OPERATORS
print("Is price under $2?", price < 2)
print("More than 5 in Stock?", quantity > 5)
print("Is price exactly $1.50", price == 1.50)
print()

# PART 4 - STRING OPERATIONS
shop_name = "Quick" + " " + "Bites"
print("Shop name:", shop_name)
print("Letters in snack name:", len(snack_name))
print("First letter: ", snack_name[0])
print()

# PART 5 - SWAPPING VALUES 
price_a = 1.50
price_b = 3.00
print("Before: price a =",price_a, "and price b =", price_b)

temp = price_a
price_a = price_b
price_b = temp

print("After: price a=", price_a, "and price b=", price_b)