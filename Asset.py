# Asset Depreciation Calculation (Straight-Line Method)

price = 12000000
salvage = 2000000
life = 4

# annual depreciation
depreciation = (price - salvage) / life

# value after 2 years
value_after_2_years = price - (depreciation * 2)

print("Annual depreciation: Rp", depreciation)
print("Laptop value after 2 years: Rp", value_after_2_years)