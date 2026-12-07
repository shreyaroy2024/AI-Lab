"""
Lab 0, Q0.1  Prime numbers up to n

Idea: A number is prime if nothing from 2 up to one less than it divides it.
Check every number from 0 to n that way and keep the ones that pass.

Input
  Enter a number: 20

Output
  Prime numbers up to 20 are: [2, 3, 5, 7, 11, 13, 17, 19]
"""


def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False
    return True


n = int(input("Enter a number: "))

primes = []
for i in range(n + 1):
    if is_prime(i):
        primes.append(i)

print("Prime numbers up to", n, "are:", primes)
