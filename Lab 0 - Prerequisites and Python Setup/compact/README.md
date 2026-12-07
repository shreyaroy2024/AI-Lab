# Compact versions, Lab 0

Shortest code that works, for copying into the lab record by hand. Each file carries its own input and output in the header, so you can write the program and the sample run straight out of it.

Run them from the repo root:

```bash
./run compact/0.1
```

Or from in here:

```bash
python 0.1_prime_numbers.py
```

## What was traded away

These are shorter because they give things up, and knowing which things is usually the viva question:

- 0.1 does not catch text that is not a number, so `abc` crashes with a `ValueError`
- 0.1 tests each number by dividing it by everything below it, O(n^2) overall, where the full version uses the Sieve of Eratosthenes, O(n log log n)
- 0.1 could stop dividing at the square root of the number and still be correct; it does not, to keep the loop as simple as the definition of a prime

Use the full versions when you want to understand the question. Use these when you need to fill pages of a lab record.
