distance = float(input("Enter travel distance (km): "))

km_per_liter = 40
fuel_price = 13000

fuel_needed = distance / km_per_liter
total_cost = fuel_needed * fuel_price

print("Fuel needed:", fuel_needed, "liters")
print("Total fuel cost: Rp", total_cost)