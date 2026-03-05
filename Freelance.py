rate = float(input("Enter pay rate per hour: "))
hours = int(input("Enter hours worked: "))
minutes = int(input("Enter minutes worke: "))

minutes_to_hour = minutes / 60

total_time = hours + minutes_to_hour

total_payment = total_time * rate

print("Total hours:", total_time)
print("Total payment:", total_payment)