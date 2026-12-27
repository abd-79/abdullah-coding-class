# STEP 1 - CREATE TUPLES FOR RECIPE DETAILS (FIXED - CANNOT BE CHANGED)
pasta = ("Pasta Arrabiata", "Italian", 20, "Medium")

print("Pasta Recipe:", pasta)
print("Name:", pasta[0])
print("Cuisine:", pasta[1])
print("Difficulty:", pasta[-1])
print()

# STEP 2 - SLICING
print("Pasta details (sliced):", pasta[1:3])
print()

# STEP 3 - ITERATE THROUGH A TUPLE
print("\nPasta Recipe details:")
for detail in pasta:
    print("-", detail)

print()

# STEP 4 - CREATE SETS FOR INGREDIENTS (NO DUPLICATES ALLOWED)
pasta_ingredients = {"tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"}

biryani_ingredients = {"rice", "chicken", "garlic", "onion", "tomato", "spices"}

print("\nPasta ingredients:", pasta_ingredients)
print("Total pasta ingredients:", len(pasta_ingredients))
print()

# STEP 5 - MODIFY THE SET
pasta_ingredients.add("parmesan")
pasta_ingredients.discard("chilli")
print("\nUpdated pasta ingredients:", pasta_ingredients)
print()

# STEP 6 - SET OPERATIONS
all_ingredients = pasta_ingredients.union(biryani_ingredients)
common = pasta_ingredients.intersection(biryani_ingredients)
only_pasta = pasta_ingredients.difference(biryani_ingredients)

print("\nAll ingredients (union):", all_ingredients)
print("common ingredients (intersection):", common)
print("Only in pasta (difference):", only_pasta)