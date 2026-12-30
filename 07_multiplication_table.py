# Takes input of a number from the user and prints its table.
number = int(input("Enter a number: "))
for i in range(1,11):
    print(f"{number} x {i} = {number * i}")