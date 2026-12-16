# Exercise 02: Use tuples to store coordinates and combine them.
my_location = (1, 2)
friend1_location = (3, 4)
friend2_location = (5, 6)
friend3_location = (7, 8)

print(my_location, friend1_location, friend2_location, friend3_location)

# Nested tuple
all_friends_nested = (friend1_location, friend2_location, friend3_location)
print(all_friends_nested)

# Combined flat tuple
all_friends_flat = friend1_location + friend2_location + friend3_location
print(all_friends_flat)