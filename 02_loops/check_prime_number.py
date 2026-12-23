# Check whether a number is prime. Example: 7 is prime, 9 is not prime.
# A prime number has no divisor except 1 and itself.

n = int(input("Enter a number: "))
is_prime = True

if n < 2:
    is_prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print(n, "is a prime number")
else:
    print(n, "is not a prime number")
