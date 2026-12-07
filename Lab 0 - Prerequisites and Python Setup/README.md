# Lab 0: Prerequisites and Python Setup

The orientation lab, the warm up before the search labs start. It is plain Python: loops, functions and lists, the pieces every later lab is built from.

| No. | Program | File | Input |
|-----|---------|------|-------|
| 0.1 | Prime numbers up to n | `0.1_prime_numbers.py` | keyboard |

## Run in your Codespace terminal

### 0.1 Prime numbers up to n

```bash
cd /workspaces/AI-Lab
./run 0.1
```

Type `20`. The answer is `2 3 5 7 11 13 17 19`, eight primes. Try `1`, `-5` and `abc` as well; each one is handled on purpose.

### The compact version

Same number with `compact/` in front, same input:

```bash
cd /workspaces/AI-Lab
./run compact/0.1
```

### Without the run script

```bash
cd "/workspaces/AI-Lab/Lab 0 - Prerequisites and Python Setup"
python 0.1_prime_numbers.py
```

## How each program works

### 0.1 Prime numbers up to n

The compact version is the direct definition: for each number, try dividing it by everything from 2 up to one less than it, and call it prime if nothing divides evenly. It is correct, but checking one number m costs up to m divisions, so checking every number up to n costs roughly n^2 / 2. For n = 100000 that is billions of steps.

The full version uses the Sieve of Eratosthenes, which turns the question around. Instead of asking "does anything divide this number", it asks "which numbers does this prime divide" and crosses them all out at once.

Walk it through for n = 20. Everything from 2 to 20 starts marked prime. 2 is marked, so cross out 4, 6, 8, ..., 20. 3 is still marked, so cross out 9, 12, 15, 18. 4 is crossed out already, so skip it. 5 * 5 = 25 is past 20, so stop. What is left, 2 3 5 7 11 13 17 19, is the answer.

Why start crossing at p * p and not 2p? Every multiple of p below p * p has a factor smaller than p, so a smaller prime has already crossed it out. For 5 that means 10, 15 and 20 were handled by 2 and 3.

Why stop at sqrt(n)? If a number up to n is composite, one of its two factors must be at most sqrt(n). So once p passes sqrt(n), anything still marked has no smaller factor and is prime.

Two edge cases decide whether the answer is right. 0 and 1 are not prime, so they are crossed out before the sieve starts, and any n below 2 gives an empty answer rather than an error.

## Complexity

| No. | Full version | Compact version |
|-----|--------------|-----------------|
| 0.1 | O(n log log n) time, O(n) space, sieve | O(n^2) time, O(1) extra space, trial division |
