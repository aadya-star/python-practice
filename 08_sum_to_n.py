# Takes input n from the user and prints sum from 1 to n.
N = int(input("Enter a number: "))
output = 0
for n in range(1,N+1):
    output = output + n
print(f"Output:",output)