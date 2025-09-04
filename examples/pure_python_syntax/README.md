# Cython with pure python syntax (python with cython types annotations)

This code is from the Cython documentation.

## Build

```bash
python setup.py build_ext --inplace
```

produces a `primeslib` python module

## Run

We compare the performance of the initial python code with the primelibs one:

```bash
python test.py
```
