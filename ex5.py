cities = ["Delhi", "Mumbai", "Pune", "Chennai",
          "Hyderabad", "Bhopal", "Indore", "Jaipur"]


print("First 4 cities =", cities[:4])

print("Last 4 cities =", cities[-4:])

cities.append("Kolkata")

cities.pop(0)

city_tuple = tuple(cities)

print("Tuple =", city_tuple)