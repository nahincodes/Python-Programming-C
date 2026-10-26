# Lab 04 - Problem 4
# sum of all primes below 1000


total = 0

for num in range(2, 1000):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        total += num

print("Sum of all primes below 1000 =", total)
