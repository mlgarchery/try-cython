import primeslib
import primes
import timeit

# Number of executions for timing
num_executions = 100

print(f"Timing primeslib.primes({num_executions}), compiled with Cython:")
print(primeslib.primes(num_executions))
first_duration = timeit.timeit(
    f"primeslib.primes({num_executions})", globals=globals(), number=num_executions
)
print(first_duration)

print(f"Timing primes.primes({num_executions}), python:")
print(primes.primes(num_executions))
second_duration = timeit.timeit(
    f"primes.primes({num_executions})", globals=globals(), number=num_executions
)
print(second_duration)
print(
    "Reduction of",
    (1 - first_duration / second_duration) * 100,
    "%",
    "of compute time with cython",
)
