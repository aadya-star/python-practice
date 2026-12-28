# Splits the total bill amount among a specified number of people.
total_bill = float(input("Enter the total amount to pay(in rupees): "))
num_of_people = int(input("Enter the total number of people to split the bill: "))
bill_per_person = total_bill / num_of_people
print(f"Each person should pay: {bill_per_person:.2f} rupees.")