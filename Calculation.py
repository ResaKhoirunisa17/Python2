# Wall Painting Area Calculation

length = float(input("Enter room length (m): "))
width = float(input("Enter room width (m): "))
height = float(input("Enter room heigth (m): "))

#luas 4 dinding
wall_area = 2 * (length * height) + 2 * (width * height)

paint_cover = 10     # 1 kaleng cat menutupi 10 m2

cans_needed = wall_area / paint_cover

print("Total wall area:", wall_area, "m2")
print("Paint cans needed:", cans_needed)