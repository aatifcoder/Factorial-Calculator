# Factorial : n * (n - 1) * (n - 2) * ... * 1
# 4! = 4 * 3 * 2 * 1

num = int(input("Enter a number : "))
factorial = 1

for i in range(num, 1, -1):
    factorial = factorial * i
print(f"Factorial : {factorial}")