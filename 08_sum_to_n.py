# Takes input n from the user and prints sum from 1 to n.
N = int(input("Enter a number: "))
output = 0
for n in range(1,N+1):
    output = output + n
print(f"The sum of 1 to {n} is {output}")
print("By the formula n * (n + 1) // 2 output is:",n * (n + 1) // 2)