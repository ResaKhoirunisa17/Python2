tax = 0.10

total_bill = float(input("Enter total bill: "))
people = int(input("Enter number of people: "))

tax_amount = total_bill * tax
total_after_tax = total_bill + tax_amount

each_person = total_after_tax / people

print("Total after tax:", total_after_tax)
print("Each person should pay:", each_person)