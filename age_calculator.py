# Calculates the age of a person based on their birth year and the current year.
birth_year = int(input("Please Enter your Birth Year: "))
current_year = 2026
current_age = current_year - birth_year
next_age = 30 - current_age
if birth_year > current_year or birth_year < 0:
    print("Invalid Birth Year. Please enter a valid year.")
elif current_age >= 30:
    print(f"You have reached 30 already! Your age is {current_age} and you turned 30 in the year {birth_year + 30}.")
else:
    print(f"Your age in {current_year} is {current_age}. ")
    print(f"You will turn 30 in {next_age} years.")
    print(f"You will turn 30 in the year {birth_year + 30}.")