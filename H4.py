num = int(input("Enter a number: "))
sum = 0
n = num
digits = len(str(num))

for i in range(digits):
    digit = n % 10
    sum += digit ** digits
    n //= 10

if sum == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")