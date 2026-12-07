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

