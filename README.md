# Prime Gaps

Find the gaps between consecutive prime numbers up to a chosen limit.

Prime gaps are the differences between successive primes. They start small and tend to grow slowly. This script lists every gap up to your limit and reports the largest one.

You can learn:
- How a simple trial division primality test works
- How to walk consecutive primes and measure differences
- That the largest gap below a limit is often much smaller than the limit itself

Learning from mistakes:
- Forgetting to handle the case of fewer than two primes leads to empty output with no message
- An off-by-one in the loop can miss the final gap or include a non-prime

How to run:
```
python prime_gaps.py 100
python prime_gaps.py 1000
```

The script needs only the Python standard library. It prints every consecutive pair and the size of the largest gap.

License: MIT
