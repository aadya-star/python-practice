# Calculates the age of a person based on their birth year and the current year.
birth_year = int(input("Please Enter your Birth Year: "))
current_year = 2026
current_age = current_year - birth_year
print(f"Your age in {current_year} is {current_age}. ")
next_age = 30 - current_age
print(f"You will turn 30 in {next_age} years.")
print(f"You will turn 30 in the year {birth_year + 30}.")