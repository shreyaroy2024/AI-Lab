"""
0.1 Prime numbers up to n

Aim: read a whole number n and print every prime from 2 to n.

Method: the Sieve of Eratosthenes. Start by assuming every number from 2 to n
is prime. Take the first one still marked, 2, and cross out all its multiples.
Move to the next number still marked, 3, and do the same. Whatever survives
was never a multiple of anything smaller, so it is prime.

Two details make it fast:
  - crossing out for p starts at p * p, because every smaller multiple of p
    (2p, 3p, ...) was already crossed out by a smaller prime;
  - the outer loop stops at sqrt(n), because a composite number up to n
    always has a factor no bigger than sqrt(n).

That is O(n log log n) time and O(n) space, against roughly O(n^2) for testing
each number by dividing it by everything below it.
"""
import sys


def primes_up_to(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
        p += 1
    return [i for i, prime in enumerate(is_prime) if prime]


def main():
    text = input("Enter a number: ").strip()
    try:
        n = int(text)
    except ValueError:
        print(f"'{text}' is not a whole number")
        return 1

    primes = primes_up_to(n)
    if not primes:
        print(f"There are no prime numbers up to {n}.")
    else:
        print(f"Prime numbers up to {n} ({len(primes)} of them):")
        print(" ".join(str(p) for p in primes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
