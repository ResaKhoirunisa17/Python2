# Family Daily Water Consumption

people = int(input("Enter number of people in the house: "))

water_per_person = 2.5  # liter per day
days = 7
liter_per_gallon = 19
price_per_gallon = 19000

# total air per minggu
weekly_water = people * water_per_person * days

#jumlah gallon (dibulatkan ke atas tanpa if)
gallons = -(-weekly_water // liter_per_gallon)

# total biaya
total_cost = gallons * price_per_gallon

print("Total weekly water:", weekly_water, "liters")
print("Gallons needed:", gallons)
print("Total budget: Rp", total_cost)